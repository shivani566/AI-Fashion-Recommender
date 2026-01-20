COLOR_COMPATIBILITY = {
    "black": ["white", "gray", "blue", "beige", "olive"],
    "white": ["black", "blue", "brown", "green"],
    "gray": ["black", "white", "navy"],
    "blue": ["white", "black", "gray", "beige"],
    "red": ["black", "white", "denim"],
    "green": ["black", "white", "brown"],
    "beige": ["black", "blue", "white"]
}

def color_score(base_color, candidate_color):
    if base_color == candidate_color:
        return 0.4
    if candidate_color in COLOR_COMPATIBILITY.get(base_color, []):
        return 1.0
    return 0.2
