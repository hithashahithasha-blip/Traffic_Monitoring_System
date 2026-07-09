import streamlit as st

st.set_page_config(
    page_title="YOLO Traffic Monitoring System",
    page_icon="🚗",
    layout="wide"
)

st.title("🚗 YOLO-Based Traffic Monitoring System")

st.subheader("AI-Powered Vehicle Detection, Counting, and Traffic Rule Assistant")

st.write("")      # Adds a blank line

st.divider()

st.header("📖 Project Description")

st.write("""
This project uses the YOLOv8 deep learning model to detect and count different
types of vehicles from images and videos.

It also includes an NLP chatbot that answers questions about traffic rules,
road signs, and driving regulations.
""")

st.header("✨ Features")

st.markdown("""
- 🚗 Detect vehicles from images
- 🎥 Detect vehicles from videos
- 📊 Count different types of vehicles
- 🤖 Traffic Rules Chatbot
- 🌐 Easy-to-use Streamlit Interface
""")

st.header("🛠 Technologies Used")

st.table({
    "Technology": [
        "Python",
        "YOLOv8",
        "OpenCV",
        "Streamlit",
        "NLP"
    ],
    "Purpose": [
        "Programming Language",
        "Vehicle Detection",
        "Image and Video Processing",
        "Frontend",
        "Traffic Rules Chatbot"
    ]
})

st.header("📌 How to Use")

st.markdown("""
1. Open the Prediction page.
2. Upload an image or video.
3. Click **Predict**.
4. View detected vehicles and counts.
5. Open the Chatbot page to ask traffic-related questions.
""")

st.divider()

st.success("✅ Developed as a Mini Project using YOLOv8, Streamlit, and NLP.")