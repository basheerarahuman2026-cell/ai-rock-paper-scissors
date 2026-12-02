import streamlit as st
import random
import tempfile
     

st.set_page_config(page_title="AI Rock Paper Scissors", page_icon="🎮")

@st.cache_resource
def load_model():
    from tensorflow.keras.models import load_model
    return load_model("keras_model[1].h5", compile=False)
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
            from PIL import Image
import numpy as np

image = Image.open(f.name).convert("RGB").resize((224, 224))
image_array = np.asarray(image, dtype=np.float32)
image_array = np.expand_dims(image_array, axis=0)

prediction = model.predict(image_array, verbose=0)
class_index = int(np.argmax(prediction[0]))

labels = open("labels[1].txt").readlines()
user = labels[class_index].strip().split(" ", 1)[-1]
user = user.strip().capitalize()

      
gestures = ["Rock 🪨", "Paper 📄", "Scissors ✂️"]

if 0 <= class_index < len(gestures):
    user = gestures[class_index]
else:
    user = "Unknown"
    gestures = ["Rock 🪨", "Paper 📄", "Scissors ✂️"]

if 0 <= class_index < len(gestures):
    user = gestures[class_index]
else:
    user = "Unknown" 
        if user == "Unknown":
            st.warning("Gesture not recognised. Try again!")
        else:
            computer = random.choice([
                "Rock 🪨", "Paper 📄", "Scissors ✂️"
            ])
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
