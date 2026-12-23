import argparse
import json
from pathlib import Path

import cv2


def detect(image):
    classifier = cv2.CascadeClassifier(str(Path(cv2.data.haarcascades) / "haarcascade_frontalface_default.xml"))
    if classifier.empty():
        raise RuntimeError("OpenCV's bundled frontal-face cascade could not be loaded.")
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    boxes = classifier.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(30, 30))
    return sorted(tuple(map(int, box)) for box in boxes)


def main():
    parser = argparse.ArgumentParser(description="Mark frontal face locations in a sample image.")
    parser.add_argument("image", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    if args.image.resolve() == args.output.resolve():
        parser.error("Use a separate path for the annotated output.")
    image = cv2.imread(str(args.image))
    if image is None:
        parser.error("The input image could not be opened.")

    boxes = detect(image)
    for x, y, width, height in boxes:
        cv2.rectangle(image, (x, y), (x + width, y + height), (90, 230, 140), 3)
    if not cv2.imwrite(str(args.output), image):
        parser.error("The annotated image could not be saved.")
    print(json.dumps({"count": len(boxes), "boxes": boxes}))


if __name__ == "__main__":
    main()
