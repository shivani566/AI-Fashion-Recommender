import numpy as np
from PIL import Image
from sklearn.cluster import KMeans
import colorsys

def center_crop(img, crop_ratio=0.6):
    w, h = img.size
    cw, ch = int(w * crop_ratio), int(h * crop_ratio)

    left = (w - cw) // 2
    top = (h - ch) // 2
    right = left + cw
    bottom = top + ch

    return img.crop((left, top, right, bottom))




def extract_color_palette(image_path):
    img = Image.open(image_path).convert("RGB")

    # Center crop
    img = center_crop(img, crop_ratio=0.6)

    pixels = np.array(img).reshape(-1, 3) / 255.0

    hsv_pixels = []
    for r, g, b in pixels:
        h, s, v = colorsys.rgb_to_hsv(r, g, b)

        # filter noise
        if v < 0.05:
            continue
        if s < 0.05 and v > 0.9:
            continue

        hsv_pixels.append((h * 360, s, v))

    if not hsv_pixels:
        # pure black fallback
        return {"hsv": [(0, 0, 0.05)]}

    return {"hsv": hsv_pixels}



