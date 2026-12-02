import streamlit as st
import random
import tempfile
from teachable_machine import TeachableMachine

st.set_page_config(page_title="AI Rock Paper Scissors", page_icon="🎮")

@st.cache_resource
def load_model():
    return TeachableMachine(
        model_path="keras_model[1].h5",
        labels_file_path="labels[1].txt"
    )

model = load_model()

st.title("🪨 ROCK • 📄 PAPER • ✂️ SCISSORS")
st.subheader("🤖 Challenge the AI!")

photo = st.camera_input("📸 Show your hand")

if st.button("🎮 PLAY NOW"):
    if photo is None:
        st.warning("Please take a picture first!")
    else:
        with tempfile.NamedTemporaryFile(suffix=".jpg") as f:
            f.write(photo.getvalue())
            f.flush()
            result = model.classify_image(f.name)

        class_name = result["class_name"]

        if "Class 1" in class_name:
            user = "Rock 🪨"
        elif "Class 2" in class_name:
            user = "Paper 📄"
        elif "Class 3" in class_name:
            user = "Scissors ✂️"
        else:
            user = "Unknown"

        if user == "Unknown":
            st.warning("Gesture not recognised. Try again!")
        else:
            computer = random.choice([
                "Rock 🪨", "Paper 📄", "Scissors ✂️"
            ])

            st.write("### Your move:", user)
            st.write("### Computer chose:", computer)

            if user == computer:
                st.info("🤝 IT'S A DRAW!")
            elif (
                (user == "Rock 🪨" and computer == "Scissors ✂️") or
                (user == "Paper 📄" and computer == "Rock 🪨") or
                (user == "Scissors ✂️" and computer == "Paper 📄")
            ):
                st.success("🎉 YOU WIN!")
            else:
                st.error("🤖 COMPUTER WINS!")
