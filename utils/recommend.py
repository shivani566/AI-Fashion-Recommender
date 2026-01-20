"""
ARCHITECTURE FREEZE v1.0
- Vision + Color + Style + Occasion signals
- Logistic-normalized scores
- Online ranker with feedback learning
- No new signals without retraining
"""




import pickle
import math
from sklearn.metrics.pairwise import cosine_similarity

from utils.feature_extractor import FeatureExtractor
from utils.color_utils import extract_color_palette
from utils.color_reasoning import classify_palette
from utils.color_compatibility import color_score
from utils.style_balance import style_balance_score
from utils.llm_explainer import build_explanation_prompt, generate_style_explanation
from utils.user_profile import user_profile
from utils.weight_learner import load_weights
from utils.user_memory import load_memory
from utils.feedback_store import log_feedback
from utils.ranker import score
from utils.ranker import update_model
from utils.ranker import score





# -------------------- helpers --------------------

def infer_occasion(style):
    if style["formality"] == "formal" and style["pattern"] == "solid":
        return "office or formal events"
    if style["formality"] == "formal":
        return "party or evening wear"
    if style["pattern"] == "printed":
        return "casual outings or travel"
    return "daily wear or college"


def occasion_score(expected, actual):
    if expected == actual:
        return 1.0
    if expected in actual or actual in expected:
        return 0.7
    return 0.3


def preference_boost(item_style, item_color, profile):
    boost = 1.0

    if item_style["fit"] == profile["preferred_fit"]:
        boost += 0.05

    if item_style["formality"] == profile["preferred_formality"]:
        boost += 0.05

    if item_color in profile["color_bias"]:
        boost *= profile["color_bias"][item_color]

    return boost



def dominant_factor(components):
    return max(components, key=components.get)


# 🔧 FIX 1: Vision score compression
def scale_vision(score, alpha=0.5):
    """Compress vision similarity to reduce dominance"""
    return score ** alpha


# -------------------- load assets --------------------

EMBEDDINGS_FILE = "data/embeddings.pkl"

with open(EMBEDDINGS_FILE, "rb") as f:
    DATABASE = pickle.load(f)

extractor = FeatureExtractor()

FACTOR_EXPLANATIONS = {
    "vision": "Visually very similar to your uploaded item",
    "color": "Color palette complements your item well",
    "style": "Fit, pattern, and formality are well aligned",
    "occasion": "Suitable for the intended occasion",
    "overall": "Balanced match across multiple factors"
}



# -------------------- main --------------------

def recommend(image_path, input_category, top_k=5):
    user_id = "demo_user"
    memory = load_memory(user_id)

    if input_category not in ["tops", "bottoms"]:
        raise ValueError("input_category must be 'tops' or 'bottoms'")

    target_category = "bottoms" if input_category == "tops" else "tops"

    candidates = [
        item for item in DATABASE
        if item["category"] == target_category
    ]

    if not candidates:
        return {
            "recommendations": [],
            "color_analysis": None,
            "ranking_logic": None,
            "llm_prompt": "",
            "explanation": ""
        }

    query_embedding = extractor.extract_from_image(image_path).flatten()
    base_palette = extract_color_palette(image_path)
    base_color, base_tone = classify_palette(base_palette["hsv"])

    base_style = {
        "fit": "regular",
        "pattern": "solid",
        "formality": "casual"
    }

    expected_occasion = "daily wear or college"
    WEIGHTS = load_weights()

    # -------------------- STEP 1: RAW SCORES --------------------

    raw_scores_list = []
    for item in candidates:
        raw_vision = cosine_similarity(
            [query_embedding],
            [item["embedding"]]
        )[0][0]
        # 🔧 FIX 2: apply vision scaling immediately
        vision = scale_vision(raw_vision)

        candidate_color = item["attributes"]["color_family"]

        style = {
            "fit": item["attributes"].get("fit", "unknown"),
            "pattern": item["attributes"].get("pattern", "unknown"),
            "formality": item["attributes"].get("formality", "unknown")
        }

        color = color_score(base_color, candidate_color)
        style_score_val = 1.0 if "unknown" in style.values() else style_balance_score(base_style, style)

        occasion = infer_occasion(style)
        occasion_s = occasion_score(expected_occasion, occasion)

        raw_scores_list.append({
            "item": item,
            "vision": vision,
            "color": color,
            "style": style_score_val,
            "occasion": occasion_s,
            "style_dict": style,
            "candidate_color": candidate_color
        })

    # -------------------- STEP 2: MIN–MAX --------------------

    def min_max(scores, key):
        vals = [s[key] for s in scores]
        return min(vals), max(vals)

    v_min, v_max = min_max(raw_scores_list, "vision")
    c_min, c_max = min_max(raw_scores_list, "color")
    s_min, s_max = min_max(raw_scores_list, "style")
    o_min, o_max = min_max(raw_scores_list, "occasion")

    # -------------------- STEP 3: NORMALIZE + WEIGHT --------------------

    results = []
    def normalize(val, min_v, max_v):
        if abs(max_v - min_v) < 1e-6:
           return 1.0
        return (val - min_v) / (max_v - min_v)

    scored_items = []
    for entry in raw_scores_list:
        norm_vision = 1 / (1 + math.exp(-4 * (entry["vision"] - 0.75)))
        norm_color    = normalize(entry["color"],    c_min, c_max)
        norm_style    = normalize(entry["style"],    s_min, s_max)
        norm_occasion = normalize(entry["occasion"], o_min, o_max)

        entry["normalized_scores"] = {
           "vision": norm_vision,
            "color": norm_color,
            "style": norm_style,
            "occasion": norm_occasion
        }
        
        scored_items.append(entry)

        def is_viable(entry):
          ns = entry["normalized_scores"]
          return (
            ns["style"] >= 0.5 or
            ns["occasion"] >= 0.6
        )

        filtered = [e for e in scored_items if is_viable(e)]

        if not filtered:
          filtered = scored_items
          fallback_used = True
        else:
          fallback_used = False

        for entry in filtered:
          ns = entry["normalized_scores"]
        # weighting logic here



        # STEP 2 FIX: vision gating
        support_signal = max(norm_color, norm_style, norm_occasion)

        gated_vision = norm_vision * (0.5 + 0.5 * support_signal)

        signals = [
           norm_vision,
           norm_color,
           norm_style,
           norm_occasion
        ]

        signals.sort(reverse=True)
        confidence = (signals[0] + signals[1]) / 2


        weighted = {
            "vision": min(gated_vision * WEIGHTS["vision"], 0.40),  # 🔧 FIX 3: hard cap
            "color": norm_color * WEIGHTS["color"],
            "style": norm_style * WEIGHTS["style"],
            "occasion": norm_occasion * WEIGHTS["occasion"]
        }

        features = [
          norm_vision,
          norm_color,
          norm_style,
          norm_occasion,
          confidence
        ]

        

        final_score = score(features)


       

        # -------------------- MEMORY --------------------

        if "preferred_colors" in memory:
            final_score += 0.02 * memory["preferred_colors"].get(entry["candidate_color"], 0)
        if "preferred_fit" in memory:
            final_score += 0.02 * memory["preferred_fit"].get(entry["style_dict"]["fit"], 0)
        if "preferred_style" in memory:
            final_score += 0.02 * memory["preferred_style"].get(entry["style_dict"]["formality"], 0)

        final_score *= preference_boost(
            entry["style_dict"],
            entry["candidate_color"],
            user_profile
        )

        # STEP 3 FIX: prevent vision dominance when styling is weak
        sorted_factors = sorted(
          weighted.items(),
          key=lambda x: x[1],
          reverse=True
        )

        top_factor, top_val = sorted_factors[0]
        second_factor, second_val = sorted_factors[1]

        if abs(top_val - second_val) <= 0.08 * sum(weighted.values()):
          dominant = "overall"
        else:
          dominant = top_factor



        results.append({
            "image": entry["item"]["image"],
            "path": entry["item"]["path"],
            "color": entry["candidate_color"],
            "style": entry["style_dict"],
            "fit": entry["style_dict"]["fit"],
            "raw_scores": {
                "vision": entry["vision"],
                "color": entry["color"],
                "style": entry["style"],
                "occasion": entry["occasion"]
            },
            "normalized_scores": entry["normalized_scores"],
            "weighted_scores": weighted,
            "features": features, 
            "final_score": round(final_score, 3),
            "dominant_factor": dominant,
            "confidence": round(confidence, 3),
            "explanation": FACTOR_EXPLANATIONS[dominant]

        })

    # -------------------- SORT + LOG --------------------

    results.sort(key=lambda x: x["final_score"], reverse=True)
    top_recommendations = results[:top_k]

    for item in top_recommendations:
        item["ranking_reason"] = FACTOR_EXPLANATIONS.get(
            item["dominant_factor"],
            "Recommended based on overall compatibility"
        )

    top = top_recommendations[0]
    weighted = top["weighted_scores"]
    total = sum(weighted.values()) or 1.0

    contributions = {
        k: round(v / total, 3)
        for k, v in weighted.items()
    }


    # -------------------- LLM --------------------

    prompt = build_explanation_prompt(
        color_family=base_color,
        tone=base_tone,
        category=input_category,
        recommendations=top_recommendations
    )

    explanation = generate_style_explanation(
        base_color=base_color,
        base_category=input_category,
        base_style=base_style,
        base_fit=base_style["fit"],
        top_rec=top,
        reason={
            "color_reason": "contrast" if top["color"] != base_color else "harmony",
            "style_reason": top["style"]["formality"],
            "fit_reason": top["fit"]
        }
    )

    return {
        "recommendations": top_recommendations,
        "color_analysis": {
            "family": base_color,
            "tone": base_tone
        },
        "ranking_logic": WEIGHTS,
        "llm_prompt": prompt,
        "explanation": explanation
    }







