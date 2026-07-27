import cv2
from ultralytics import YOLO


model = YOLO("yolo11n.pt")

cap = cv2.VideoCapture(0)


while True:
    success, frame = cap.read()

    if not success:
        print("Failed to access webcam.")
        break

    results = model.track(
        frame,
        persist=True,
        conf=0.5
    )

    annotated_frame = results[0].plot()

    cv2.imshow(
        "YOLO Object Detection and Tracking",
        annotated_frame
    )

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break


cap.release()
cv2.destroyAllWindows()