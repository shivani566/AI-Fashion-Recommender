import json
import os

MEMORY_FILE = "data/user_memory.json"

def load_memory(user_id):
    if not os.path.exists(MEMORY_FILE):
        return {}
    with open(MEMORY_FILE, "r") as f:
        data = json.load(f)
    return data.get(user_id, {})

def update_memory(user_id, interaction):
    if os.path.exists(MEMORY_FILE):
        with open(MEMORY_FILE, "r") as f:
            data = json.load(f)
    else:
        data = {}

    user_data = data.get(user_id, {
        "preferred_colors": {},
        "preferred_fit": {},
        "preferred_style": {}
    })

    # update color
    color = interaction["color"]
    user_data["preferred_colors"][color] = user_data["preferred_colors"].get(color, 0) + 1

    # update fit
    fit = interaction["fit"]
    user_data["preferred_fit"][fit] = user_data["preferred_fit"].get(fit, 0) + 1

    # update style
    style = interaction["style"]["formality"]
    user_data["preferred_style"][style] = user_data["preferred_style"].get(style, 0) + 1

    data[user_id] = user_data

    with open(MEMORY_FILE, "w") as f:
        json.dump(data, f, indent=2)
