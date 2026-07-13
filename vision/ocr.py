import os
import cv2
import pytesseract


class OCR:

    def __init__(self):
        # Agar Tesseract PATH da bo'lmasa, shu qatorni o'zgartirasan:
        # pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
        pass

    def read_image(self, image_path, lang="eng"):

        if not os.path.exists(image_path):
            return None

        image = cv2.imread(image_path)

        text = pytesseract.image_to_string(
            image,
            lang=lang
        )

        return text.strip()

    def read_uzbek(self, image_path):
        return self.read_image(image_path, "uzb")

    def read_russian(self, image_path):
        return self.read_image(image_path, "rus")

    def read_english(self, image_path):
        return self.read_image(image_path, "eng")


ocr = OCR()