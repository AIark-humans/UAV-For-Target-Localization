# Vision-Based Unmanned Aerial Vehicle (UAV) Target Localization

[Watch the 22-second tracking demo](https://youtu.be/G-FhhhPU7_8).

I made a single camera estimate how far away a known-size marker was and how far it sat from the center of the frame. I wrote that tracking software for Scout Drone, a quadcopter my team assembled at Southern Methodist University (SMU). The demo shows the display updating the marker’s distance and horizontal and vertical offsets in real time.

**Independent test results:** The vision system recorded **1.9% mean absolute error** and **3.3% root mean square error** in tests separate from the calibration measurements. [Test and calibration details](#testing-and-calibration)

**Judged symposium presentation:** At SMU’s [Governor’s Science and Technology Champions’ Academy](https://www.smu.edu/lyle/centers-and-institutes/caruth/youth-programs-and-camps/governors-science-and-technology-champions-academy) symposium, our team presented the quadcopter and the vision algorithm I wrote to a panel of expert judges.

I calibrated the model with 66 measurements at 22 distances. A partially obscured marker could appear smaller and give an unreliable distance estimate. That limitation led me to study how multiple cameras could share viewpoints in [Canopy & Carousel](https://github.com/AIark-humans/Canopy-Carousel).

## Demonstration

<p align="center">
  <a href="https://youtu.be/G-FhhhPU7_8"><img src="assets/screenshots/target-tracking-example.png" alt="Tracking view showing the red target and the center reference marker" width="640"></a>
  <br>
  <a href="https://youtu.be/G-FhhhPU7_8"><strong>▶ Watch the 22-second tracking demo on YouTube</strong></a>
</p>

<p align="center">
  <a href="assets/platform/assembled-uav-platform.png"><img src="assets/platform/assembled-uav-platform.png" alt="The assembled quadcopter used for the SMU team project" width="640"></a>
  <br>
  <em>Scout Drone, the quadcopter my team assembled at SMU.</em>
</p>

## How it works

1. **Isolate the marker.** Convert each frame to hue, saturation and value (HSV) and combine two hue ranges because red wraps around the hue scale. Use morphological opening and closing to remove speckles and fill small holes.
2. **Select the target.** Filter contours by area and by how much of their enclosing circle they fill. Select the largest contour that passes both checks.
3. **Estimate distance.** Pass the detected radius in pixels to a piecewise calibration model. The tracker uses an inverted linear fit below 50 pixels and an inverted exponential fit with empirical corrections at larger sizes.
4. **Show alignment.** Convert the target's displacement from the center of the frame into horizontal and vertical offsets in centimeters. Draw a line between the target and the center reference point.

## Testing and calibration

The independent test results above were reported in the Scout Drone symposium presentation (slide 5), which lists an operating height of up to 6 ft for the demonstration setup.

The separate calibration dataset contains **66 pixel-size measurements at 22 distances from 5 to 110 cm**, with three measurements per distance. The fitting script reports in-sample residuals, not independently measured tracking accuracy. Distance estimates are specific to the camera and marker setup. Use a calibration that matches the camera, image resolution, marker size, and pixel-size convention used by the detector.

The offset calculation treats estimated distance as depth along the camera's optical axis and assumes a **72° horizontal field of view** and square pixels. Positive horizontal offsets point right and positive vertical offsets point down in the image.

## Repository structure

| File | Purpose |
| --- | --- |
| [src/main.py](src/main.py) | Camera input and tracking display |
| [src/imageprocessing.py](src/imageprocessing.py) | Color masking and marker detection |
| [src/tracking.py](src/tracking.py) | Distance and offset calculations |
| [calibration/distance_model.py](calibration/distance_model.py) | Calibration measurements, model fitting, and fit errors |
| [models/](models/) | Saved calibration parameters |
