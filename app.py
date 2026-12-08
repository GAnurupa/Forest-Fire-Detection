import streamlit as st
import tensorflow as tf
import numpy as np
from PIL import Image

# Page configuration
st.set_page_config(
    page_title="Forest Fire Detection",
    page_icon="🔥",
    layout="centered"
)

# Load trained model
@st.cache_resource
def load_fire_model():
    return tf.keras.models.load_model(
        "artifacts/forest_fire_model.keras"
    )

model = load_fire_model()

# Application title
st.title("🔥 Forest Fire Detection System")
st.write(
    "Upload a forest image to detect whether fire is present."
)

# Upload image
uploaded_file = st.file_uploader(
    "Choose a forest image",
    type=["jpg", "jpeg", "png", "webp"]
)

if uploaded_file is not None:

    image = Image.open(uploaded_file).convert("RGB")

    st.image(image, caption="Uploaded Image",
             use_container_width=True)

    if st.button("Detect Forest Fire"):

        # Preprocessing (same as notebook)
        image = image.resize((224, 224))
        image_array = np.array(image, dtype=np.float32)
        image_array = image_array / 255.0
        image_array = np.expand_dims(image_array, axis=0)

        # Prediction
        prediction = model.predict(image_array, verbose=0)[0][0]

        if prediction >= 0.5:
            st.error("🔥 FIRE DETECTED")
            confidence = prediction * 100
        else:
            st.success("🌳 NO FIRE DETECTED")
            confidence = (1 - prediction) * 100

        st.metric(
            "Prediction Confidence",
            f"{confidence:.2f}%"
        )

        st.write(f"Fire Probability: {prediction*100:.2f}%")
        st.write(
            f"Non-Fire Probability: {(1-prediction)*100:.2f}%"
        )

st.warning(
    "This is an AI-based prediction system. "
    "Always verify fire alerts through reliable sources."
)
