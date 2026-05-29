import streamlit as st
from ultralytics import YOLO
import cv2
import numpy as np
from PIL import Image

# Page config
st.set_page_config(page_title="YOLO Object Detection", layout="wide")

# Load YOLO model
@st.cache_resource
def load_model():
    return YOLO("yolov8n.pt")

model = load_model()

# Title
st.title("🧠 YOLO Object Detection Web App")
st.markdown("Advanced object detection using **YOLOv8**")

# Sidebar
st.sidebar.header("⚙️ Settings")
confidence = st.sidebar.slider("Confidence Threshold", 0.1, 1.0, 0.4)

mode = st.sidebar.radio(
    "Select Mode",
    ["Image Upload", "Live Webcam"]
)

# ---------------- IMAGE UPLOAD ----------------
if mode == "Image Upload":
    uploaded_file = st.file_uploader(
        "📤 Upload an Image",
        type=["jpg", "jpeg", "png"]
    )

    if uploaded_file:
        image = Image.open(uploaded_file)
        img_array = np.array(image)

        st.subheader("📷 Original Image")
        st.image(image, use_container_width=True)

        results = model(img_array, conf=confidence)
        annotated_img = results[0].plot()

        st.subheader("✅ Detected Objects")
        st.image(annotated_img, use_container_width=True)

        st.subheader("📊 Detection Details")
        for box in results[0].boxes:
            cls = int(box.cls[0])
            conf = float(box.conf[0])
            label = model.names[cls]
            st.write(f"🔹 **{label}** — `{conf:.2f}`")

# ---------------- LIVE WEBCAM ----------------
elif mode == "Live Webcam":
    st.warning("⚠️ Press STOP to end webcam")

    start = st.button("▶️ START WEBCAM")
    stop = st.button("⏹️ STOP WEBCAM")

    frame_window = st.image([])

    if start:
        cap = cv2.VideoCapture(0)

        while cap.isOpened():
            ret, frame = cap.read()
            if not ret:
                break

            results = model(frame, conf=confidence)
            annotated_frame = results[0].plot()

            frame_window.image(annotated_frame, channels="BGR")

            if stop:
                break

        cap.release()
