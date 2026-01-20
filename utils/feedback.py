from utils.user_memory import update_memory
from utils.feedback_store import log_feedback
from utils.ranker import update_model


def handle_feedback(rec: dict, clicked: bool):
    """
    Converts user interaction into a learning signal
    """

    # 1. Safety checks (non-negotiable)
    if "features" not in rec:
        raise ValueError("rec must contain 'features' for feedback learning")

    features = rec["features"]

    # 2. Confidence-aware weighting
    confidence = rec.get("confidence", 0.5)
    confidence = max(0.1, min(confidence, 1.0))  # clamp

    # 3. Label engineering
    # clicked  -> positive signal
    # not click -> weak negative (not hard dislike)
    if clicked:
        label = +1.0 * confidence
    else:
        label = -0.3 * confidence

    # 4. Update ranker
    update_model(features, label)




def register_click(user_id, item):
    # 1. user memory (personalization)
    interaction = {
        "color": item["color"],
        "fit": item["fit"],
        "style": item["style"]
    }
    update_memory(user_id, interaction)

    # 2. system learning (ranking weights)
    log_feedback(
        image=item["image"],
        dominant_factor=item["dominant_factor"]
    )


