import cv2


class Scanner:

    def __init__(self):
        self.detector = cv2.QRCodeDetector()

    def scan(self):

        cap = cv2.VideoCapture(0)

        while True:

            ret, frame = cap.read()

            if not ret:
                break

            data, points, _ = self.detector.detectAndDecode(frame)

            if data:

                cv2.putText(
                    frame,
                    data,
                    (20, 40),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.8,
                    (0, 255, 0),
                    2
                )

                if points is not None:

                    points = points.astype(int)

                    for i in range(len(points[0])):

                        pt1 = tuple(points[0][i])

                        pt2 = tuple(points[0][(i + 1) % len(points[0])])

                        cv2.line(frame, pt1, pt2, (0, 255, 0), 2)

            cv2.imshow("JARVIS QR Scanner", frame)

            key = cv2.waitKey(1)

            if key == 27:   # ESC
                break

        cap.release()
        cv2.destroyAllWindows()


scanner = Scanner()