import cv2


class FaceDetector:

    def __init__(self):
        self.face = cv2.CascadeClassifier(
            cv2.data.haarcascades +
            "haarcascade_frontalface_default.xml"
        )

    def detect(self):

        camera = cv2.VideoCapture(0)

        while True:

            ret, frame = camera.read()

            if not ret:
                break

            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

            faces = self.face.detectMultiScale(
                gray,
                scaleFactor=1.2,
                minNeighbors=5,
                minSize=(40, 40)
            )

            for (x, y, w, h) in faces:

                cv2.rectangle(
                    frame,
                    (x, y),
                    (x + w, y + h),
                    (0, 255, 0),
                    2
                )

                cv2.putText(
                    frame,
                    "Face",
                    (x, y - 10),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.7,
                    (0, 255, 0),
                    2
                )

            cv2.imshow("JARVIS Face Detection", frame)

            key = cv2.waitKey(1)

            if key == 27:  # ESC
                break

        camera.release()
        cv2.destroyAllWindows()


face_detector = FaceDetector()