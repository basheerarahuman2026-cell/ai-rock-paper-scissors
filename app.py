
import streamlit as st
import random
import numpy as np
from PIL import Image
from tensorflow.keras.models import load_model

st.set_page_config(
    page_title="AI Rock Paper Scissors",
    page_icon="🎮"
)

@st.cache_resource
def get_model():
    return load_model("keras_model[1].h5", compile=False)

model = get_model()

st.title("🪨 ROCK • 📄 PAPER • ✂️ SCISSORS")
st.subheader("🤖 Challenge the AI!")
st.write("Show your hand to the camera and play!")

if "you_score" not in st.session_state:
    st.session_state.you_score = 0

if "computer_score" not in st.session_state:
    st.session_state.computer_score = 0

photo = st.camera_input("📸 Show your hand")

if st.button("🎮 PLAY NOW"):
    if photo is None:
        st.warning("Please take a picture first!")
    else:
        image = Image.open(photo).convert("RGB")

        height = model.input_shape[1]
        width = model.input_shape[2]

        image = image.resize((width, height))
        image_array = np.asarray(image, dtype=np.float32)
        image_array = (image_array / 127.5) - 1
        image_array = np.expand_dims(image_array, axis=0)

        prediction = model.predict(image_array, verbose=0)
        class_index = int(np.argmax(prediction[0]))

        gestures = [
            "Rock 🪨",
            "Paper 📄",
            "Scissors ✂️"
        ]

        user = gestures[class_index]
        computer = random.choice(gestures)

        st.write("### Your move:", user)
        st.write("### Computer chose:", computer)

        if user == computer:
            st.info("🤝 IT'S A DRAW!")

        elif (
            (user == "Rock 🪨" and computer == "Scissors ✂️")
            or (user == "Paper 📄" and computer == "Rock 🪨")
            or (user == "Scissors ✂️" and computer == "Paper 📄")
        ):
            st.success("🎉 YOU WIN!")
            st.session_state.you_score += 1

        else:
            st.error("🤖 COMPUTER WINS!")
            st.session_state.computer_score += 1

st.write("---")
st.subheader("🏆 SCORE")
st.write("You:", st.session_state.you_score)
st.write("Computer:", st.session_state.computer_score)

if st.button("🔄 RESET SCORE"):
    st.session_state.you_score = 0
    st.session_state.computer_score = 0
    st.rerun()

