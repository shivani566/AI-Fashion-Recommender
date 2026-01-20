from color_namer import rgb_to_color_name
from style_rules import COLOR_PAIRINGS, FOOTWEAR_RULES, ACCESSORY_RULES

def generate_explanation(dominant_colors, input_category):
    color_names = [rgb_to_color_name(c) for c in dominant_colors]
    primary_color = color_names[0]

    pairing_colors = COLOR_PAIRINGS.get(primary_color, ["neutral"])

    explanation = (
        f"The uploaded item has dominant {primary_color} tones. "
        f"Colors like {', '.join(pairing_colors)} complement it well, "
        "creating a balanced and stylish outfit."
    )

    footwear = FOOTWEAR_RULES[input_category]
    accessories = ACCESSORY_RULES[input_category]

    return {
        "primary_color": primary_color,
        "recommended_colors": pairing_colors,
        "footwear": footwear,
        "accessories": accessories,
        "explanation": explanation
    }
