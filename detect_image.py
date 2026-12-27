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
    parser.add_argument("output", type=Path, nargs="?")
    parser.add_argument("--count-only", action="store_true", help="Print JSON without saving an image")
    args = parser.parse_args()
    if args.count_only == (args.output is not None):
        parser.error("Choose either an output path or --count-only.")
    if args.output and args.output.exists():
        parser.error("Output already exists. Choose a new filename.")
    if args.output and args.image.resolve() == args.output.resolve():
        parser.error("Use a separate path for the annotated output.")
    if args.output and args.output.suffix.lower() not in {".jpg", ".jpeg", ".png"}:
        parser.error("Choose a .png, .jpg or .jpeg output.")
    image = cv2.imread(str(args.image))
    if image is None:
        parser.error("The input image could not be opened.")

    boxes = detect(image)
    if args.count_only:
        print(json.dumps({"count": len(boxes), "boxes": boxes}))
        return
    for x, y, width, height in boxes:
        cv2.rectangle(image, (x, y), (x + width, y + height), (90, 230, 140), 3)
    try:
        ok, encoded = cv2.imencode(args.output.suffix, image)
        if not ok:
            parser.error("Unsupported output format.")
        with args.output.open("xb") as stream:
            stream.write(encoded.tobytes())
    except (cv2.error, OSError):
        parser.error("The annotated image could not be saved.")
    print(json.dumps({"count": len(boxes), "boxes": boxes}))


if __name__ == "__main__":
    main()
