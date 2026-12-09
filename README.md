# Unmanned Aerial Vehicle (UAV) Target Localization

I wrote the single-camera tracking software for a quadcopter my team assembled at Southern Methodist University (SMU). It estimated the distance to a marker of known size and its horizontal and vertical offsets from the center of the frame.

<p align="center">
  <a href="https://youtu.be/G-FhhhPU7_8"><img src="assets/screenshots/target-tracking-example.png" alt="Tracking demo" width="640"></a>
</p>

[Watch the tracking demo](https://youtu.be/G-FhhhPU7_8)

## Problem

Our team needed to locate a marker for a package drop. I designed the tracking algorithm. My teammates led the hardware work, and I soldered connections on the quadcopter, including the flight computer.

## What I did

I used hue, saturation, and value (HSV) color filtering and contour detection to identify the red target. I calibrated the distance estimate against the marker’s radius in pixels using 66 measurements at 22 distances (5–110 cm). The software also converts the marker's position in the image into horizontal and vertical offsets.

<p align="center">
  <img src="assets/platform/assembled-uav-platform.png" alt="Our assembled quadcopter" width="640">
</p>

## Results

| Metric | Independent test result |
| --- | ---: |
| Mean absolute error | 1.9% |
| Root-mean-square error | 3.3% |

We reported these errors in our symposium presentation. The test measurements were separate from the 66 measurements used for calibration. The model is specific to the camera and marker, and partial occlusion can distort its distance estimate. This limitation led me to study multiple viewpoints in [Canopy & Carousel](https://github.com/AIark-humans/Canopy-Carousel).

[Source code](src/) · [Calibration](calibration/) · [Technical notes](TECHNICAL_NOTES.md)

## Recognition

Our team presented the quadcopter and tracking software at the Governor's Science and Technology Champions' Academy symposium at SMU.
