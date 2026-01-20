import json
import os
from datetime import datetime

FEEDBACK_FILE = "data/feedback.json"


def _to_python(obj):
    if isinstance(obj, dict):
        return {k: _to_python(v) for k, v in obj.items()}
    if isinstance(obj, list):
        return [_to_python(v) for v in obj]
    if hasattr(obj, "item"):  # numpy scalar
        return obj.item()
    return obj


def log_feedback(image, dominant_factor, contributions=None,clicked=1):
    entry = {
        "image": image,
        "dominant_factor": dominant_factor,
        "timestamp": datetime.utcnow().isoformat(),
        "clicked":clicked
    }

    if contributions:
        entry["contributions"] = _to_python(contributions)

    # Safe read
    if os.path.exists(FEEDBACK_FILE):
        try:
            with open(FEEDBACK_FILE, "r") as f:
                data = json.load(f)
                if not isinstance(data, list):
                    data = []
        except json.JSONDecodeError:
            # corrupted file → reset
            data = []
    else:
        data = []

    data.append(entry)

    # Safe write (atomic-ish)
    with open(FEEDBACK_FILE, "w") as f:
        json.dump(data, f, indent=2)



