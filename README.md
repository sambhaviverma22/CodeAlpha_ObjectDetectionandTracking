# Object Detection and Tracking

A real-time Object Detection and Tracking application built using Python, OpenCV, and YOLO. The application uses a webcam as a live video source, detects objects in real time, and tracks detected objects using unique tracking IDs.

This project was developed as part of my **Artificial Intelligence Internship at CodeAlpha**.

## Features

* Real-time object detection using a webcam
* Object detection using the YOLO model
* Real-time video processing using OpenCV
* Bounding boxes around detected objects
* Object labels displayed on detected objects
* Confidence-based detection filtering
* Object tracking with unique tracking IDs
* Persistent tracking as objects move
* Real-time display of detection and tracking results

## Technologies Used

* Python
* OpenCV
* Ultralytics YOLO
* YOLO11n
* Computer Vision
* Object Detection
* Object Tracking

## How It Works

The application follows these steps:

```text
Webcam
   ↓
OpenCV captures video frames
   ↓
YOLO detects objects
   ↓
Confidence threshold filters detections
   ↓
YOLO tracking assigns tracking IDs
   ↓
Bounding boxes and labels are displayed
   ↓
Objects are tracked as they move
```

## Project Structure

```text
ObjectDetectionandTracking
│
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/sambhaviverma22/CodeAlpha_ObjectDetectionandTracking.git
```

### 2. Open the Project Folder

```bash
cd CodeAlpha_ObjectDetectionandTracking
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

For Windows CMD:

```bash
venv\Scripts\activate
```

For Windows PowerShell:

```powershell
venv\Scripts\Activate.ps1
```

### 5. Install Required Packages

```bash
pip install -r requirements.txt
```

### 6. Run the Application

```bash
python main.py
```

The application will open your default webcam and start detecting and tracking objects in real time.

Press **Q** to close the application.

## Example Objects to Detect

The YOLO model can detect various common objects, including:

* Person
* Cell phone
* Laptop
* Bottle
* Chair
* Car
* Bicycle
* Dog
* Cat
* Backpack
* Keyboard
* Mouse

## Internship Task

**Organization:** CodeAlpha

**Domain:** Artificial Intelligence

**Task:** Task 4 - Object Detection and Tracking

**Internship Project:** Object Detection and Tracking

## Future Improvements

* Add support for video file input
* Add object counting
* Add FPS display
* Add detection statistics
* Add the ability to select different YOLO models
* Add a graphical user interface
* Save processed videos
* Add support for custom-trained object detection models

## Author

**Sambhavi Verma**

This project was created as part of my Artificial Intelligence Internship at CodeAlpha.
