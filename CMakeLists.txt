cmake_minimum_required(VERSION 3.10)
project(FaceDetection)

# Find OpenCV
find_package(OpenCV REQUIRED)
include_directories(${OpenCV_INCLUDE_DIRS})

# Add the executable
add_executable(FaceDetection main.cpp)
target_link_libraries(FaceDetection ${OpenCV_LIBS})