WEIGHTS = {
    "vision": 0.55,
    "color": 0.20,
    "style": 0.15,
    "occasion": 0.10
}

def get_weights():
    return WEIGHTS

def update_weights(new_weights):
    # update existing weights
    WEIGHTS.update(new_weights)

    # normalize so sum == 1
    total = sum(WEIGHTS.values())
    for k in WEIGHTS:
        WEIGHTS[k] /= total

    return WEIGHTS


