def suggest_accessories(base_category, base_color, base_style, recommendations):
    """
    Returns footwear + accessories suggestions based on outfit context
    """

    suggestions = {
        "footwear": "",
        "accessories": []
    }

    formality = base_style.get("formality", "casual")

    # Footwear logic
    if formality == "formal":
        suggestions["footwear"] = "Leather loafers or formal shoes"
        suggestions["accessories"].append("Leather belt")
        suggestions["accessories"].append("Classic wristwatch")

    elif formality == "casual":
        suggestions["footwear"] = "Clean sneakers or casual shoes"
        suggestions["accessories"].append("Minimal watch")

    else:
        suggestions["footwear"] = "Neutral footwear"
        suggestions["accessories"].append("Simple accessories")

    # Color-aware tweak
    if base_color in ["black", "white", "grey"]:
        suggestions["accessories"].append("Silver or black-toned accessories")
    else:
        suggestions["accessories"].append("Neutral-colored accessories")

    return suggestions
