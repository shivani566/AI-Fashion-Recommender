import os
import pickle
import numpy as np
from feature_extractor import FeatureExtractor
from color_utils import extract_color_palette
from color_reasoning import classify_palette

DATA_DIR = "data"
OUTPUT_FILE = "data/embeddings.pkl"

extractor = FeatureExtractor()
database = []

STYLE_MAP = {
    "top1.jpg": {
        "fit": "regular",
        "pattern": "solid",
        "formality": "casual"
    },
    "top2.jpg": {
        "fit": "slim",
        "pattern": "solid",
        "formality": "casual"
    },
    "top4.jpg": {
        "fit": "loose",
        "pattern": "solid",
        "formality": "formal"
    },
    "top3.jpg": {
        "fit": "regular",
        "pattern": "printed",
        "formality": "casual"
    },
    "top5.jpg": {
        "fit": "regular",
        "pattern": "striped",
        "formality": "semi-formal"
    },
    "jeans1.jpg": {
        "fit": "slim",
        "pattern": "solid",
        "formality": "casual"
    },
    "jeans2.jpg": {
        "fit": "regular",
        "pattern": "solid",
        "formality": "casual"
    },
    "jeans3.jpg": {
        "fit": "loose",
        "pattern": "solid",
        "formality": "formal"
    },
    "jeans4.jpg": {
        "fit": "slim",
        "pattern": "solid",
        "formality": "formal"
    },
    "jeans5.jpg": {
        "fit": "slim",
        "pattern": "printed",
        "formality": "casual"
    }
}


for category in ["tops", "bottoms"]:
    folder_path = os.path.join(DATA_DIR, category)

    for img_name in os.listdir(folder_path):
        img_path = os.path.join(folder_path, img_name)

        try:
            # 1. Visual embedding
            embedding = extractor.extract_from_image(img_path).flatten()

            # 2. Color attributes (Layer 2 starts here)
            palette = extract_color_palette(img_path)
            color_family, tone = classify_palette(palette["hsv"])

            style = STYLE_MAP.get(
              img_name,
              {
                "fit": "unknown",
                "pattern": "unknown",
                "formality": "unknown"
              }
            )


            database.append({
                "image": img_name,
                "path": img_path,
                "category": category,
                "embedding": embedding,
                "attributes": {
                    "color_family": color_family,
                    "tone": tone,
                    "fit": style["fit"],
                    "pattern": style["pattern"],
                    "formality": style["formality"]
                }
            })

            print(f"Processed: {img_name}")

        except Exception as e:
            print(f"Skipped {img_name}: {e}")

with open(OUTPUT_FILE, "wb") as f:
    pickle.dump(database, f)

print("✅ Embeddings saved successfully.")

