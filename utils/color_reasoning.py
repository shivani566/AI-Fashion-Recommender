def classify_palette(hsv_palette):
    """
    hsv_palette: list of (h, s, v)
    """

    avg_h = sum(h for h, s, v in hsv_palette) / len(hsv_palette)
    avg_s = sum(s for h, s, v in hsv_palette) / len(hsv_palette)
    avg_v = sum(v for h, s, v in hsv_palette) / len(hsv_palette)

    # 1. Darkness check
    if avg_v < 0.35 and avg_s < 0.15:
       return "black", "dark"


    # 2. Neutral check
    if avg_s < 0.15:
        if avg_v > 0.85:
            return "white", "light"
        else:
            return "gray", "neutral"

    # 3. Hue-based classification
    if avg_h < 15 or avg_h >= 345:
        color = "red"
    elif avg_h < 45:
        color = "orange"
    elif avg_h < 70:
        color = "yellow"
    elif avg_h < 160:
        color = "green"
    elif avg_h < 260:
        color = "blue"
    else:
        color = "purple"

    tone = "light" if avg_v > 0.7 else "medium"

    return color, tone

