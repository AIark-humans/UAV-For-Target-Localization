# Vision-Based UAV Target Localization

My team assembled a quadcopter during an SMU summer program. I was responsible for visual tracking and wrote an OpenCV pipeline that uses a single camera to detect a red circular marker, estimate its distance, and show how far it is from the center of the camera view.

## Demonstration

[Recorded tracking demo (MP4)](https://github.com/AIark-humans/UAV-For-Target-Localization/raw/refs/heads/main/assets/demos/target-localization-demo.mp4).

<p align="center">
  <a href="assets/screenshots/target-tracking-example.png"><img src="assets/screenshots/target-tracking-example.png" alt="Tracking view showing the red target and the center reference marker" width="720"></a>
  <br>
  <em>Tracking interface showing the detected target and its alignment.</em>
</p>

<p align="center">
  <a href="assets/platform/assembled-uav-platform.png"><img src="assets/platform/assembled-uav-platform.png" alt="The assembled quadcopter used for the SMU team project" width="560"></a>
  <br>
  <em>The quadcopter my team assembled at SMU.</em>
</p>

## How it works

1. **Isolate the marker.** Convert each frame to HSV and combine two hue ranges because red wraps around the hue scale. Use morphological opening and closing to remove speckles and fill small holes.
2. **Select the target.** Filter contours by area and by how much of their enclosing circle they fill. Select the largest contour that passes both checks.
3. **Estimate distance.** Pass the detected radius in pixels to a piecewise calibration model. The tracker uses an inverted linear fit below 50 pixels and an inverted exponential fit with empirical corrections at larger sizes.
4. **Show alignment.** Convert the target's displacement from the center of the frame into horizontal and vertical offsets in centimeters. Draw a line between the target and the center reference point.

## Calibration

The dataset contains **66 pixel-size measurements at 22 distances from 5 to 110 cm**, with three measurements per distance. The fitting script reports in-sample residuals, not independently measured tracking accuracy. Distance estimates are specific to the camera and marker setup. Use a calibration that matches the camera, image resolution, marker size, and pixel-size convention used by the detector.

The offset calculation treats estimated distance as depth along the camera's optical axis and assumes a **72° horizontal field of view** and square pixels. Positive horizontal offsets point right and positive vertical offsets point down in the image.

I found that a partially obscured marker could give an unreliable distance reading because the detector measured a different apparent size. That problem led me to study how drones could coordinate their camera views in [Canopy & Carousel](https://github.com/AIark-humans/Canopy-Carousel).

## Repository structure

| File | Purpose |
| --- | --- |
| [src/main.py](src/main.py) | Camera input and tracking display |
| [src/imageprocessing.py](src/imageprocessing.py) | Color masking and marker detection |
| [src/tracking.py](src/tracking.py) | Distance and offset calculations |
| [calibration/distance_model.py](calibration/distance_model.py) | Calibration measurements, model fitting, and fit errors |
| [models/](models/) | Saved calibration parameters |
