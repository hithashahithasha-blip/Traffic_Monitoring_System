import streamlit as st

# ----------------------------------------------------
# Page Configuration
# ----------------------------------------------------
st.set_page_config(
    page_title="Traffic Rules Chatbot",
    page_icon="🤖",
    layout="wide"
)

# ----------------------------------------------------
# Title
# ----------------------------------------------------
st.title("🤖 Traffic Rules Chatbot")

st.write(
    "Ask questions about traffic rules, road signs, and driving regulations."
)

st.divider()

# ----------------------------------------------------
# Traffic Knowledge Base
# ----------------------------------------------------

traffic_rules = {
    "red light": "🔴 A red traffic light means STOP. Wait until the signal turns green.",
    "green light": "🟢 A green traffic light means GO if the road is clear.",
    "yellow light": "🟡 A yellow light means slow down and prepare to stop.",
    "helmet": "🪖 Wearing a helmet is compulsory for two-wheeler riders.",
    "seat belt": "🚗 Seat belts are compulsory for both the driver and passengers.",
    "speed limit": "🚦 Always follow the speed limit shown on road signs.",
    "zebra crossing": "🚶 Give priority to pedestrians at zebra crossings.",
    "no parking": "🚫 Parking is prohibited in No Parking zones.",
    "u turn": "↩️ Take a U-turn only where it is permitted.",
    "overtake": "🚘 Overtake only when it is safe and legal.",
    "traffic sign": "🚸 Traffic signs provide important warnings and road information.",
    "mobile": "📱 Avoid using a mobile phone while driving.",
    "drunk": "🍺 Never drive after consuming alcohol.",
    "license": "🪪 Always carry a valid driving license while driving.",
    "documents": "📄 Keep your driving license, insurance, and vehicle registration with you."
}

# ----------------------------------------------------
# User Input
# ----------------------------------------------------

question = st.text_input("💬 Ask your question")

# ----------------------------------------------------
# Button
# ----------------------------------------------------

if st.button("Get Answer"):

    if question.strip() == "":
        st.warning("Please enter a question.")

    else:

        found = False

        for key, answer in traffic_rules.items():

            if key in question.lower():

                st.success(answer)

                found = True

                break

        if not found:

            st.info(
                "❓ Sorry! I can answer only traffic-related questions."
            )

# ----------------------------------------------------
# Example Questions
# ----------------------------------------------------

st.divider()

st.subheader("Example Questions")

st.markdown("""
- What does a red light mean?
- Why should I wear a helmet?
- What is the speed limit?
- Can I use a mobile phone while driving?
- What is a zebra crossing?
- What documents should I carry?
""")