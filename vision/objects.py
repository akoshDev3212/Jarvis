from ultralytics import YOLO
import cv2


class ObjectDetector:

    def __init__(self):
        # Birinchi ishga tushganda model avtomatik yuklab olinadi
        self.model = YOLO("yolov8n.pt")

    def detect(self):

        cap = cv2.VideoCapture(0)

        while True:

            ret, frame = cap.read()

            if not ret:
                break

            results = self.model(frame)

            annotated = results[0].plot()

            cv2.imshow("JARVIS Object Detection", annotated)

            key = cv2.waitKey(1)

            if key == 27:  # ESC
                break

        cap.release()
        cv2.destroyAllWindows()


object_detector = ObjectDetector()