import streamlit as st
import random

# ⚠️ MUST be first Streamlit command
st.set_page_config(page_title="Snake Water Gun", page_icon="🎮")

# Title
st.title("🐍 Snake 💧 Water 🔫 Gun Game")

# --------------------------
# 🔹 Game Data (constants)
# --------------------------
CHOICE_MAP = {"s": 1, "w": -1, "g": 0}
NAME_MAP = {
    "s": "Snake 🐍",
    "w": "Water 💧",
    "g": "Gun 🔫",
}
REVERSE_MAP = {
    -1: "Water 💧",
    0: "Gun 🔫",
    1: "Snake 🐍",
}

# --------------------------
# 🔹 Game Logic Function
# --------------------------
def get_result(you, computer):
    if you == computer:
        return "tie"
    elif (computer - you == 1) or (computer - you == -2):
        return "win"
    else:
        return "lose"

# --------------------------
# 🔹 UI Input
# --------------------------
choice = st.selectbox("Choose one:", ["s", "w", "g"])

# --------------------------
# 🔹 Game Execution
# --------------------------
if st.button("Play Game 🎮"):

    you = CHOICE_MAP[choice]
    computer = random.choice([0, 1, -1])

    result = get_result(you, computer)

    # Output
    st.write(f"🤖 Computer: {REVERSE_MAP[computer]}")
    st.write(f"🧑 You: {NAME_MAP[choice]}")

    # Result Display
    if result == "tie":
        st.info("It's a Tie 🤝")
    elif result == "win":
        st.success("🎉 You Win!")
    else:
        st.error("😢 You Lose!")