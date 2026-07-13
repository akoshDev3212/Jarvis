import cv2


class Camera:

    def __init__(self):
        self.cap = None

    def start(self, index=0):
        self.cap = cv2.VideoCapture(index)

        if not self.cap.isOpened():
            print("Camera topilmadi.")
            return

        while True:
            ret, frame = self.cap.read()

            if not ret:
                break

            cv2.imshow("JARVIS Camera", frame)

            key = cv2.waitKey(1)

            if key == 27:  # ESC
                break

        self.stop()

    def capture(self, filename="data/capture.jpg"):

        cap = cv2.VideoCapture(0)

        ret, frame = cap.read()

        if ret:
            cv2.imwrite(filename, frame)

        cap.release()

        return filename

    def stop(self):

        if self.cap:
            self.cap.release()

        cv2.destroyAllWindows()


camera = Camera()