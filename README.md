# 🧠 YOLO Object Detection Web App

A real-time object detection web application built with **YOLOv8** and **Streamlit**. Supports both image uploads and live webcam detection — right in your browser.

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-Framework-red?logo=streamlit)
![YOLOv8](https://img.shields.io/badge/YOLOv8-Ultralytics-purple)
![License](https://img.shields.io/badge/License-MIT-green)

---

## 📸 Features

- 📤 **Image Upload Mode** — Upload any JPG/PNG image and detect objects instantly
- 🎥 **Live Webcam Mode** — Real-time object detection through your webcam feed
- 🎚️ **Adjustable Confidence Threshold** — Fine-tune detection sensitivity via a sidebar slider
- 📊 **Detection Details** — See all detected object labels with their confidence scores
- ⚡ **Fast Inference** — Powered by YOLOv8n (nano), optimized for speed

---

## 🗂️ Project Structure

```
yolo-object-detection/
│
├── app.py                # Main Streamlit application
├── yolov8n.pt            # YOLOv8 nano pre-trained model weights
├── requirements.txt      # Python dependencies
└── README.md             # Project documentation
```

---

## 🚀 Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/yolo-object-detection.git
cd yolo-object-detection
```

### 2. Create a Virtual Environment (Recommended)

```bash
python -m venv venv
source venv/bin/activate        # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the App

```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`.

---

## 📦 Requirements

```
ultralytics
streamlit
opencv-python
pillow
numpy
```

> Python **3.8 or higher** is recommended.

---

## 🖥️ Usage

### Image Upload
1. Select **Image Upload** from the sidebar
2. Click **Browse files** and upload a `.jpg`, `.jpeg`, or `.png` image
3. The app displays the original image, the annotated result, and a table of all detected objects with confidence scores

### Live Webcam
1. Select **Live Webcam** from the sidebar
2. Click **▶️ START WEBCAM** to begin real-time detection
3. Click **⏹️ STOP WEBCAM** to end the session

### Confidence Threshold
Use the **Confidence Threshold** slider in the sidebar to control how strict detections are (default: `0.4`).

---

## 🤖 Model

This project uses **YOLOv8n** (YOLOv8 Nano) from [Ultralytics](https://github.com/ultralytics/ultralytics):
- Trained on the **COCO dataset** (80 object classes)
- Optimized for **speed** while maintaining solid accuracy
- Model file: `yolov8n.pt` (included in the repo)

---

## 🛠️ Tech Stack

| Tool | Purpose |
|---|---|
| [Ultralytics YOLOv8](https://github.com/ultralytics/ultralytics) | Object detection model |
| [Streamlit](https://streamlit.io/) | Web application framework |
| [OpenCV](https://opencv.org/) | Video/image processing |
| [Pillow](https://python-pillow.org/) | Image handling |
| [NumPy](https://numpy.org/) | Array operations |

---

## 📌 Notes

- The webcam feature requires browser permission to access your camera
- For best performance, use a machine with a dedicated GPU
- The `yolov8n.pt` model will be auto-downloaded by Ultralytics if not present locally

---

## 🙌 Acknowledgements

- [Ultralytics](https://github.com/ultralytics/ultralytics) for the YOLOv8 framework
- [Streamlit](https://streamlit.io/) for making ML apps easy to build

---

## 📄 License

This project is licensed under the [MIT License](LICENSE).
