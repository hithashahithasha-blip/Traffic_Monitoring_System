import streamlit as st
from ultralytics import YOLO
from PIL import Image
import cv2
import tempfile
import pandas as pd

# -------------------------------------------------
# Page Configuration
# -------------------------------------------------
st.set_page_config(
    page_title="Prediction",
    page_icon="🚗",
    layout="wide"
)

st.title("🚗 YOLO Traffic Vehicle Detection")

st.write("Detect and count vehicles from images and videos.")

# -------------------------------------------------
# Load YOLO Model
# -------------------------------------------------
model = YOLO("yolov8n.pt")

vehicle_classes = ["car", "bus", "truck", "motorcycle", "bicycle"]

# -------------------------------------------------
# Select Input
# -------------------------------------------------
input_type = st.radio(
    "Choose Input Type",
    ["Image", "Video"]
)

# =====================================================
# IMAGE DETECTION
# =====================================================

if input_type == "Image":

    uploaded_image = st.file_uploader(
        "Upload Image",
        type=["jpg", "jpeg", "png"]
    )

    if uploaded_image is not None:

        image = Image.open(uploaded_image)

        st.image(
            image,
            caption="Uploaded Image",
            use_container_width=True
        )

        if st.button("🚀 Detect Vehicles"):

            results = model(image)

            annotated = results[0].plot()

            st.image(
                annotated,
                caption="Detection Result",
                use_container_width=True
            )

            counts = {
                "Car": 0,
                "Bus": 0,
                "Truck": 0,
                "Motorcycle": 0,
                "Bicycle": 0
            }

            for box in results[0].boxes:

                cls = int(box.cls[0])
                name = model.names[cls]

                if name == "car":
                    counts["Car"] += 1

                elif name == "bus":
                    counts["Bus"] += 1

                elif name == "truck":
                    counts["Truck"] += 1

                elif name == "motorcycle":
                    counts["Motorcycle"] += 1

                elif name == "bicycle":
                    counts["Bicycle"] += 1

            st.subheader("Vehicle Count")

            df = pd.DataFrame(
                counts.items(),
                columns=["Vehicle", "Count"]
            )

            st.table(df)

            st.success(
                f"Total Vehicles Detected : {sum(counts.values())}"
            )

# =====================================================
# VIDEO DETECTION
# =====================================================

else:

    uploaded_video = st.file_uploader(
        "Upload Video",
        type=["mp4", "avi", "mov"]
    )

    if uploaded_video is not None:

        st.video(uploaded_video)

        if st.button("🎥 Start Detection"):

            # Save uploaded video
            temp_file = tempfile.NamedTemporaryFile(delete=False)
            temp_file.write(uploaded_video.read())
            temp_file.close()

            cap = cv2.VideoCapture(temp_file.name)

            stframe = st.empty()

            progress = st.progress(0)

            total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))

            frame_no = 0

            vehicle_total = 0

            while cap.isOpened():

                success, frame = cap.read()

                if not success:
                    break

                results = model(frame)

                annotated_frame = results[0].plot()

                # Display frame in Streamlit
                stframe.image(
                    annotated_frame,
                    channels="BGR",
                    use_container_width=True
                )

                # Count vehicles
                for box in results[0].boxes:

                    cls = int(box.cls[0])
                    name = model.names[cls]

                    if name in vehicle_classes:
                        vehicle_total += 1

                frame_no += 1

                if total_frames > 0:
                    progress.progress(
                        min(frame_no / total_frames, 1.0)
                    )

            cap.release()

            st.success("✅ Video Detection Completed!")

            st.success(
                f"Vehicles Detected During Video : {vehicle_total}"
            )