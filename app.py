import streamlit as st
import tensorflow as tf
from tensorflow.keras.preprocessing.image import load_img, img_to_array
import numpy as np
import os
import sqlite3
from PIL import Image




# Database Setup
def init_db():
    conn = sqlite3.connect("users.db")
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, username TEXT UNIQUE, password TEXT)''')
    conn.commit()
    conn.close()

# User Authentication
def signup(username, password):
    conn = sqlite3.connect("users.db")
    c = conn.cursor()
    try:
        c.execute("INSERT INTO users (username, password) VALUES (?, ?)", (username, password)) 
        conn.commit()
        return True
    except sqlite3.IntegrityError:
        return False
    finally:
        conn.close()

def login(username, password):
    conn = sqlite3.connect("users.db")
    c = conn.cursor()
    c.execute("SELECT * FROM users WHERE username = ? AND password = ?", (username, password))
    user = c.fetchone()
    conn.close()
    return user

# Initialize Database
init_db()

# Load Model
MODEL_PATH = "oral_cancer_model.h5"
model = tf.keras.models.load_model(MODEL_PATH)

IMG_SIZE = (224, 224)

def predict_image(image_path, model):
    img = load_img(image_path, target_size=IMG_SIZE)
    img_array = img_to_array(img) / 255.0
    img_array = np.expand_dims(img_array, axis=0)
    prediction = model.predict(img_array)[0][0]
    return "Cancer" if prediction > 0.5 else "Normal"

st.set_page_config(page_title="OraScan", page_icon="🦷", layout="centered")
st.sidebar.title("Navigation")
menu = st.sidebar.radio("Go to", ["Login", "Signup", "Prediction", "Logout"])

if "authenticated" not in st.session_state:
    st.session_state.authenticated = False

if menu == "Signup":
    st.subheader("Create an Account")
    new_user = st.text_input("Username")
    new_password = st.text_input("Password", type="password")
    if st.button("Signup"):
        if signup(new_user, new_password):
            st.success("🎉 Account created! Go to Login.")
        else:
            st.error("⚠️ Username already taken.")

elif menu == "Login":
    st.subheader("Login")
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")
    if st.button("Login"):
        if login(username, password):
            st.session_state.authenticated = True
            st.session_state.username = username
            st.success("✅ Logged in successfully! Navigate to Prediction page.")
        else:
            st.error("❌ Invalid credentials")

elif menu == "Logout":
    st.session_state.authenticated = False
    st.success("👋 Logged out successfully!")

elif menu == "Prediction":
    if st.session_state.authenticated:
        st.title("🦷 OraScan")
        st.markdown("### Upload an Image to Check for Oral Cancer")
        uploaded_file = st.file_uploader("Choose an Image", type=["jpg", "png", "jpeg"])
        if uploaded_file is not None:
            image = Image.open(uploaded_file)
            st.image(image, caption="Uploaded Image", use_column_width=True)
            st.markdown("Processing Image... ⏳")
            
            image_path = "temp.jpg"
            image.save(image_path)
            result = predict_image(image_path, model)
            
            st.markdown("### Prediction Result")
            if result == "Cancer":
                st.error("⚠️ The model detected signs of Oral Cancer. Please consult a doctor.")
            else:
                st.success("✅ The model detected no signs of Oral Cancer.")
            
            st.markdown("💡 *This AI model is for preliminary detection. Always consult a medical professional.*")
    else:
        st.warning("🔒 Please log in to access the Prediction page.")
