# Unmanned Aerial Vehicle (UAV) Target Localization

**Summary:** I wrote the camera software for a quadcopter my team assembled at Southern Methodist University (SMU). Using a single camera, it estimated a known marker's distance and horizontal and vertical offsets.

[![Tracking demo](https://github.com/AIark-humans/UAV-For-Target-Localization/blob/main/assets/screenshots/target-tracking-example.png)](https://youtu.be/G-FhhhPU7_8)

[Watch the tracking demo](https://youtu.be/G-FhhhPU7_8)

## Problem

We wanted to locate a marker from a drone's camera without using a separate range sensor.

## What I did

I used hue, saturation and value (HSV) color filtering and contour detection to identify the red marker. I calibrated distance against its pixel radius using 66 measurements at 22 distances (5–110 cm). The software also converts the marker's position in the image into horizontal and vertical offsets.

![Our assembled quadcopter](https://github.com/AIark-humans/UAV-For-Target-Localization/blob/main/assets/platform/assembled-uav-platform.png)

## Results

| Metric | Independent test result |
| --- | ---: |
| Mean absolute error | 1.9% |
| Root mean square error | 3.3% |

These errors were reported in our symposium presentation using tests separate from calibration. The model is specific to the camera and marker, and partial occlusion can distort its distance estimate. This limitation led me to study multiple viewpoints in [Canopy & Carousel](https://github.com/AIark-humans/Canopy-Carousel).

[Source code](https://github.com/AIark-humans/UAV-For-Target-Localization/blob/main/src/) · [Calibration](https://github.com/AIark-humans/UAV-For-Target-Localization/blob/main/calibration/) · [Technical notes](TECHNICAL_NOTES.md)

## Recognition

Our team presented the quadcopter and tracking software at the Governor's Science and Technology Champions' Academy symposium at SMU.