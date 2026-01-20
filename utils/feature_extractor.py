import torch
import torch.nn as nn
from torchvision import models, transforms
from PIL import Image
import numpy as np
from pathlib import Path


class FeatureExtractor:
    def __init__(self):
        # Load pretrained ResNet50
        self.device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

        model = models.resnet50(pretrained=True)

        # Remove final classification layer
        self.model = nn.Sequential(*list(model.children())[:-1])
        self.model.eval()
        self.model.to(self.device)

        # Image preprocessing (VERY IMPORTANT)
        self.transform = transforms.Compose([
            transforms.Resize((224, 224)),
            transforms.ToTensor(),
            transforms.Normalize(
                mean=[0.485, 0.456, 0.406],
                std=[0.229, 0.224, 0.225]
            )
        ])

    def extract_from_image(self, image_path):
        image = Image.open(image_path).convert("RGB")
        image = self.transform(image)
        image = image.unsqueeze(0).to(self.device)

        with torch.no_grad():
            features = self.model(image)

        # Flatten: (1, 2048, 1, 1) → (2048,)
        features = features.squeeze().cpu().numpy()
        return features

    def extract_from_folder(self, folder_path):
        folder_path = Path(folder_path)
        embeddings = []
        image_names = []

        for img_path in folder_path.iterdir():
            if img_path.suffix.lower() in [".jpg", ".png", ".jpeg"]:
                emb = self.extract_from_image(img_path)
                embeddings.append(emb)
                image_names.append(img_path.name)

        embeddings = np.array(embeddings)
        return embeddings, image_names
