import streamlit as st
from utils.recommend import recommend
from utils.feedback_store import log_feedback
from utils.feedback import handle_feedback
from PIL import Image
import os


# ---------------- Page Config ----------------
st.set_page_config(
    page_title="AI Fashion Recommendation",
    layout="wide"
)

st.title("👕 AI Fashion Recommendation System")

# ---------------- Inputs ----------------
uploaded_file = st.file_uploader(
    "Upload clothing image",
    type=["jpg", "png", "jpeg"]
)

category = st.selectbox(
    "Select category",
    ["tops", "bottoms"]
)

# ---------------- Main Logic ----------------
if uploaded_file and category:
    image = Image.open(uploaded_file)
    st.image(image, caption="Uploaded Item", width=300)

    # Save temp image
    temp_path = f"temp_{uploaded_file.name}"
    image.save(temp_path)

    # Run recommendation
    output = recommend(
        image_path=temp_path,
        input_category=category,
        top_k=3
    )

    st.divider()
    st.subheader("Recommended Pairings")

    # ---------------- Recommendations + Feedback ----------------
    for idx, rec in enumerate(output["recommendations"]):
       st.image(rec["path"], width=220)
       st.caption(f"Final Score: {round(rec['final_score'], 3)}")
       st.metric(
          "Model confidence",
          rec["confidence"]
        )

       st.info(f"Why this item? {rec['explanation']}")
       dominant = rec["dominant_factor"]
       strength = rec["weighted_scores"][dominant]

       st.progress(min(strength, 1.0))




       with st.expander("See score breakdown"):
            st.write({
               "Vision similarity": round(rec["weighted_scores"]["vision"], 3),
               "Color compatibility": round(rec["weighted_scores"]["color"], 3),
                "Style match": round(rec["weighted_scores"]["style"], 3),
               "Occasion fit": round(rec["weighted_scores"]["occasion"], 3),
        })

       col1, col2 = st.columns(2)

       with col1:
          if st.button("👍 Like", key=f"like_{idx}"):
              log_feedback(
                  image=rec["image"],
                  dominant_factor=rec["dominant_factor"],
                  contributions=rec["weighted_scores"]
                )
              handle_feedback(rec, clicked=True)
              st.success("Positive feedback learned")
              st.rerun()

       with col2:
          if st.button("👎 Dislike", key=f"dislike_{idx}"):
             handle_feedback(rec, clicked=False)
             st.warning("Negative feedback learned")
             st.rerun()


       st.divider()


        

    # ---------------- Explanation ----------------
    st.subheader("Why this works")
    st.write(output["explanation"])
    


    # Cleanup
    os.remove(temp_path)

else:
    st.info("Upload an image and select a category to get recommendations.")



