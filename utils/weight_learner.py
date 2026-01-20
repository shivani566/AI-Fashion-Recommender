import json
import os

FEEDBACK_FILE = "data/feedback.json"
WEIGHTS_FILE = "data/learned_weights.json"

DEFAULT_WEIGHTS = {
    "vision": 0.35,
    "color": 0.15,
    "style": 0.25,
    "occasion": 0.25
}


def load_weights():
    if os.path.exists(WEIGHTS_FILE):
        with open(WEIGHTS_FILE, "r") as f:
            return json.load(f)
    return DEFAULT_WEIGHTS.copy()


def learn_from_feedback(lr=0.05):
    if not os.path.exists(FEEDBACK_FILE):
        return load_weights()

    with open(FEEDBACK_FILE, "r") as f:
        feedback = json.load(f)

    if not feedback:
        return load_weights()

    weights = load_weights()

    for entry in feedback:
        if "contributions" not in entry:
            continue

        clicked = entry.get("clicked", 0)
        direction = 1 if clicked else -1

        for factor, contrib in entry["contributions"].items():
            if factor in weights:
                weights[factor] += direction * lr * contrib

    # ---- normalization + floor ----
    for k in weights:
        weights[k] = max(weights[k], 0.05)

    total = sum(weights.values())
    for k in weights:
        weights[k] = round(weights[k] / total, 3)

    with open(WEIGHTS_FILE, "w") as f:
        json.dump(weights, f, indent=2)

    return weights


