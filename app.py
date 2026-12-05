
import streamlit as st
import tensorflow as tf
import numpy as np
import sqlite3
from PIL import Image
import os

# Page Configuration
st.set_page_config(
    page_title="OraScan",
    page_icon="🦷",
    layout="centered"
)

# Database Setup
def init_db():
    conn = sqlite3.connect("users.db")
    c = conn.cursor()
    c.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY,
            username TEXT UNIQUE,
            password TEXT
        )
    """)
    conn.commit()
    conn.close()


def signup(username, password):
    conn = sqlite3.connect("users.db")
    c = conn.cursor()

    try:
        c.execute(
            "INSERT INTO users (username, password) VALUES (?, ?)",
            (username, password)
        )
        conn.commit()
        return True
    except sqlite3.IntegrityError:
        return False
    finally:
        conn.close()


def login(username, password):
    conn = sqlite3.connect("users.db")
    c = conn.cursor()

    c.execute(
        "SELECT * FROM users WHERE username=? AND password=?",
        (username, password)
    )

    user = c.fetchone()
    conn.close()
    return user


init_db()

# Load TFLite Model
MODEL_PATH = "oral_cancer_model.tflite"


@st.cache_resource
def load_tflite_model():
    interpreter = tf.lite.Interpreter(
        model_path=MODEL_PATH
    )
    interpreter.allocate_tensors()
    return interpreter


interpreter = load_tflite_model()

input_details = interpreter.get_input_details()
output_details = interpreter.get_output_details()

IMG_SIZE = (224, 224)


# Image Prediction
def predict_image(image, interpreter):

    image = image.convert("RGB")
    image = image.resize(IMG_SIZE)

    img_array = np.array(image).astype(np.float32)
    img_array = img_array / 255.0

    img_array = np.expand_dims(img_array, axis=0)

    interpreter.set_tensor(
        input_details[0]["index"],
        img_array
    )

    interpreter.invoke()

    prediction = interpreter.get_tensor(
        output_details[0]["index"]
    )

    return float(prediction[0][0])


# Sidebar Navigation
st.sidebar.title("Navigation")

menu = st.sidebar.radio(
    "Go to",
    ["Login", "Signup", "Prediction", "Logout"]
)

if "authenticated" not in st.session_state:
    st.session_state.authenticated = False


# Signup
if menu == "Signup":

    st.subheader("Create an Account")

    new_user = st.text_input("Username")
    new_password = st.text_input(
        "Password",
        type="password"
    )

    if st.button("Signup"):

        if not new_user or not new_password:
            st.warning("Please enter username and password.")

        elif signup(new_user, new_password):
            st.success("Account created! Go to Login.")

        else:
            st.error("Username already taken.")


# Login
elif menu == "Login":

    st.subheader("Login")

    username = st.text_input("Username")
    password = st.text_input(
        "Password",
        type="password"
    )

    if st.button("Login"):

        if login(username, password):

            st.session_state.authenticated = True
            st.session_state.username = username

            st.success(
                "Logged in successfully! Go to Prediction."
            )

        else:
            st.error("Invalid credentials.")


# Prediction
elif menu == "Prediction":

    if st.session_state.authenticated:

        st.title("🦷 OraScan")

        st.markdown(
            "### Upload an Image for Oral Image Analysis"
        )

        uploaded_file = st.file_uploader(
            "Choose an Image",
            type=["jpg", "png", "jpeg"]
        )

        if uploaded_file is not None:

            image = Image.open(uploaded_file).convert("RGB")

            st.image(
                image,
                caption="Uploaded Image",
                use_container_width=True
            )

            if st.button("Analyze Image"):

                with st.spinner("Processing image..."):

                    score = predict_image(
                        image,
                        interpreter
                    )

                st.markdown("### Model Output")

                st.metric(
                    "Raw model score",
                    f"{score:.6f}"
                )

                st.info(
                    "This is the model's numerical output. "
                    "Cancer/Normal classification will be "
                    "enabled after verifying the training "
                    "class mapping and preprocessing."
                )

                st.warning(
                    "This experimental AI application is "
                    "not a diagnostic tool. Consult a qualified "
                    "medical professional for diagnosis."
                )

    else:

        st.warning(
            "Please log in to access the Prediction page."
        )


# Logout
elif menu == "Logout":

    st.session_state.authenticated = False

    st.success("Logged out successfully!")
