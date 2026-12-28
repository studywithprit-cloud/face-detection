# Face Detection with OpenCV

Detect faces in a still image and save an annotated copy. The command also returns a count and bounding boxes as JSON.

**Python · OpenCV 4**

## How it works

The Python script uses OpenCV’s bundled frontal-face cascade. It loads the source, detects regions in grayscale and draws boxes on the output image.

![Sample image with the detected face marked](face-sample-marked.png)

## Run locally

Use Python in an isolated environment. The dependency pin keeps the project on OpenCV 4, which provides the cascade API used here.

```powershell
python -m pip install -r requirements.txt
python detect_image.py astronaut-sample.png annotated.png
```

## What to check

The supplied astronaut sample produced one bounding box during a local check. Inspect `annotated.png` and compare the rectangle with the returned coordinates.

## Scope and limitations

Use separate input and output paths. Detection locates a face without establishing identity. The sample is NASA’s public-domain astronaut photograph of Eileen Collins from [scikit-image](https://scikit-image.org/docs/stable/api/skimage.data.html#skimage.data.astronaut). The marked copy adds the detected rectangle.

## Inspect without exporting

Run python detect_image.py astronaut-sample.png --count-only for JSON with a count and bounding boxes in x, y, width, height order. The command leaves no annotated copy. For image output choose a new filename. Existing files are protected. Run python -m unittest -v for the Python checks. The detector can miss faces and produce false positives.

## Validate marked image output extensions

Choose a new .jpg, .jpeg or .png file when saving marked results. Count-only mode writes no images.

## C++ image check

Install the OpenCV development package and its cascade data. Run these commands from the repository root on Ubuntu with libopencv-dev and opencv-data installed.

    cmake -S . -B build
    cmake --build build
    ./build/FaceDetection /usr/share/opencv4/haarcascades/haarcascade_frontalface_default.xml astronaut-sample.png

The image check prints the number of detections. Omitting the image opens the default webcam. Press Q to quit.
