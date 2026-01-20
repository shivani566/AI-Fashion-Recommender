import os
import pickle
import numpy as np

MODEL_FILE = "data/ranker.pkl"
LR = 0.05

DEFAULT_WEIGHTS = np.array([0.35, 0.15, 0.25, 0.25, 0.0])

# ------------------ Load / Init ------------------

def load_model():
    if not os.path.exists(MODEL_FILE):
        return None
    with open(MODEL_FILE, "rb") as f:
        return pickle.load(f)

def init_model(n_features):
    model = {
        "weights": DEFAULT_WEIGHTS[:n_features].copy(),
        "bias": 0.0
    }
    save_model(model)
    return model


def save_model(model):
    os.makedirs("data", exist_ok=True)
    with open(MODEL_FILE, "wb") as f:
        pickle.dump(model, f)

# ------------------ Scoring ------------------
def score(features):
    model = load_model()
    features = np.array(features, dtype=float)

    if model is None:
        return float(np.dot(DEFAULT_WEIGHTS, features))

    w = model["weights"]

    # ---- FEATURE MISMATCH SAFETY ----
    if len(w) != len(features):
        model = init_model(len(features))
        w = model["weights"]

    b = model["bias"]
    return float(np.dot(w, features) + b)


# ------------------ Learning ------------------

def update_model(features, label, lr=LR):
    features = np.array(features, dtype=float)
    model = load_model()

    if model is None or len(model["weights"]) != len(features):
        model = init_model(len(features))

    w = model["weights"]
    b = model["bias"]

    y_pred = np.dot(w, features) + b
    error = label - y_pred

    model["weights"] = w + lr * error * features
    model["bias"] = b + lr * error

    save_model(model)
    print("UPDATED WEIGHTS:", model["weights"], "BIAS:", model["bias"])





