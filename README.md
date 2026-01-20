👕 AI Fashion Recommendation System
similarity, color harmony, style balance, occasion fit, and user feedback–driven learning.

This project combines computer vision, rule-based reasoning, and an online learning ranker to simulate how real-world recommendation systems evolve with user interaction.



🚀 Key Features

Vision-based similarity using image embeddings (cosine similarity)

Color compatibility reasoning (palette extraction + harmony rules)

Style & occasion matching (fit, pattern, formality)

Confidence-aware ranking (prevents vision-only dominance)

Online learning ranker (learns from user likes)

Explainable recommendations (why this item was suggested)

Streamlit UI for interactive demo





🧠 System Architecture

Image Upload
   ↓
Feature Extraction (Vision Embeddings)
   ↓
Rule-Based Scoring
   ├─ Vision similarity
   ├─ Color compatibility
   ├─ Style balance
   └─ Occasion fit
   ↓
Feature Vector
   ↓
Online Learning Ranker (Linear Model)
   ↓
Final Ranking + Explanation
   ↓
User Feedback → Model Update





📊 Ranking Logic

Each recommendation is scored using:

Vision similarity (compressed & gated)

Color compatibility

Style balance

Occasion fit

Confidence score (top-2 signal strength)

These are combined into a feature vector:

[vision, color, style, occasion, confidence]


A lightweight online linear ranker learns weights from user feedback (👍 Like).





🧪 Learning From Feedback

User clicks are logged

Feedback updates ranking weights using gradient updates

Model stored in data/ranker.pkl

Cold-start safe (falls back to default weights)

This simulates real recommender system learning, not static scoring.





🖥️ Tech Stack

Python

Streamlit – UI

scikit-learn – cosine similarity

NumPy

PIL

Pickle – model persistence







📂 Project Structure
ai-fashion-recommendation/
│
├── app.py                     # Streamlit app
├── utils/
│   ├── recommend.py           # Core recommendation pipeline
│   ├── ranker.py              # Online learning ranker
│   ├── feedback.py            # Feedback handling
│   ├── feedback_store.py      # Feedback logging
│   ├── weight_learner.py      # Rule-weight learning
│   └── feature_extractor.py
│
├── data/
│   ├── embeddings.pkl
│   ├── ranker.pkl             # Learned model
│   └── feedback.json
│
├── requirements.txt
└── README.md






▶️ How to Run
pip install -r requirements.txt
streamlit run app.py


Upload a clothing image → get recommendations → like items → model learns.





▶️ How to Run
pip install -r requirements.txt
streamlit run app.py


Upload a clothing image → get recommendations → like items → model learns.





👩‍💻 Author

Shivani Jain
Aspiring Data / AI Engineer
2026 Graduate.
