# app.py (Streamlit deployment)
import streamlit as st
import tensorflow as tf
import numpy as np
from PIL import Image
import matplotlib.pyplot as plt

@st.cache_resource
def load_model():
    return tf.keras.models.load_model('mnist_model.h5')

st.title("MNIST Digit Classifier")
st.write("Upload a handwritten digit image (28x28 pixels)")

uploaded_file = st.file_uploader("Choose an image...", type=["png", "jpg"])
if uploaded_file is not None:
    image = Image.open(uploaded_file).convert('L')
    image = image.resize((28, 28))
    image_array = np.array(image) / 255.0
    image_array = image_array.reshape(1, 28, 28, 1)
    
    model = load_model()
    prediction = model.predict(image_array)
    predicted_digit = np.argmax(prediction)
    
    st.image(image, caption='Uploaded Image', use_column_width=True)
    st.write(f"Predicted Digit: {predicted_digit}")
    st.write(f"Confidence: {prediction[0][predicted_digit]:.2f}")