#include <opencv2/opencv.hpp>
#include <iostream>

using namespace cv;
using namespace std;

int main(int argc, char** argv) {
    // Load the pre-trained Haar Cascade model for face detection
    CascadeClassifier faceCascade;
    if (!faceCascade.load(argc > 1 ? argv[1] : "haarcascade_frontalface_default.xml")) {
        cerr << "Error loading Haar Cascade file!" << endl;
        return -1;
    }

    if (argc == 3) {
        Mat image = imread(argv[2], IMREAD_GRAYSCALE);
        if (image.empty()) return 2;
        vector<Rect> faces;
        faceCascade.detectMultiScale(image, faces, 1.1, 5, 0, Size(30, 30));
        cout << faces.size() << endl;
        return 0;
    }
    if (argc > 3) return 2;

    VideoCapture cap(0); // 0 for webcam, or replace with "image.jpg" for an image
    if (!cap.isOpened()) {
        cerr << "Error opening camera or image file!" << endl;
        return -1;
    }

    Mat frame;
    while (true) {
        // Capture a frame from the camera or load an image
        cap >> frame;
        if (frame.empty()) {
            cerr << "Empty frame captured!" << endl;
            break;
        }

        // Convert the frame to grayscale (required for face detection)
        Mat grayFrame;
        cvtColor(frame, grayFrame, COLOR_BGR2GRAY);

        // Detect faces in the grayscale frame
        vector<Rect> faces;
        faceCascade.detectMultiScale(grayFrame, faces, 1.1, 3, 0, Size(30, 30));

        // Draw rectangles around the detected faces
        for (const auto& face : faces) {
            rectangle(frame, face, Scalar(0, 255, 0), 2); // Green rectangle
        }

        // Display the frame with detected faces
        imshow("Face Detection", frame);

        // Press 'q' to exit the loop
        if (waitKey(30) == 'q') {
            break;
        }
    }

    // Release the camera and close all windows
    cap.release();
    destroyAllWindows();

    return 0;
}