def rgb_to_color_name(rgb):
    r, g, b = rgb
    brightness = (r + g + b) / 3

    if brightness < 60:
        return "black"
    if brightness > 200:
        return "white"

    if r > 150 and g < 100 and b < 100:
        return "red"
    if r < 100 and g > 150 and b < 100:
        return "green"
    if r < 100 and g < 100 and b > 150:
        return "blue"
    if r > 150 and g > 150 and b < 100:
        return "yellow"

    return "neutral"

