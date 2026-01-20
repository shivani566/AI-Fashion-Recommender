def build_explanation_prompt(color_family, tone, category, recommendations):
    rec_names = [r["image"] for r in recommendations[:3]]

    prompt = f"""
You are a fashion stylist.

The user uploaded a {category} with {tone} {color_family} tones.
Recommended items: {', '.join(rec_names)}.

Explain in 2–3 sentences:
- why these items pair well
- focus on color harmony, contrast, and overall balance
- keep it simple and human, no technical terms
"""

    return prompt


def generate_style_explanation(
    base_color,
    base_category,
    top_rec,
    **kwargs   # absorb unused arguments safely
):
    factor = top_rec.get("dominant_factor", "vision")

    explanation = []

    if factor == "vision":
        explanation.append(
            "This pairing works because the overall look and visual structure align naturally."
        )
    elif factor == "color":
        explanation.append(
            "The color combination creates balance and contrast, making the outfit visually appealing."
        )
    elif factor == "style":
        explanation.append(
            "Both pieces follow a similar style direction, keeping the outfit consistent."
        )
    elif factor == "occasion":
        explanation.append(
            "This outfit is better suited for the intended occasion than other options."
        )

    explanation.append(
        "Neutral footwear and minimal accessories will complete the look without overpowering it."
    )

    return " ".join(explanation)






