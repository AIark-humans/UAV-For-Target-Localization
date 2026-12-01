# Vision-Based UAV Target Localization

I independently developed an OpenCV-based perception system for detecting a red circular target, estimating its distance from apparent pixel size, and calculating camera-relative horizontal and vertical offsets. The project originated during an SMU summer program, where my team assembled a standard UAV airframe. This repository documents the computer-vision software and distance-calibration workflow.

## Demonstration

[Watch the recorded target-tracking demonstration](assets/demos/target-localization-demo.mp4).

![Target tracking example](assets/screenshots/target-tracking-example.png)

*Example camera view showing the detected target, center reference marker, and alignment line.*

## Physical platform

![Assembled UAV platform](assets/platform/assembled-uav-platform.png)

*UAV platform assembled with a team during the SMU summer program.*

## How it works

1. Convert each camera frame to HSV and combine two hue ranges to isolate red pixels.
2. Clean the mask with morphological opening and closing.
3. Filter contours by area and circular fill, then select the largest accepted target.
4. Estimate distance with the supplied exponential and linear calibration parameters.
5. Convert the target's image offset into camera-relative horizontal and vertical offsets and display the result.

The overlay displays `Distance` and `Offset: (x, y)` in centimeters. Positive X points right; positive Y points down in the image. The application also draws a line from the detected target to the center reference marker. These offsets are relative to the camera, not world coordinates.

## Repository structure

| Path | Purpose |
| --- | --- |
| `src/main.py` | Camera loop, display windows, target-to-center line, and distance/offset overlay. |
| `src/imageprocessing.py` | Red-color masking, mask cleanup, contour filtering, and target detection. |
| `src/tracking.py` | Piecewise distance estimation and conversion of image offsets into centimeters. |
| `calibration/distance_model.py` | The 66 calibration samples and the model-fitting script. |
| `models/` | Exponential and linear pixel-distance model parameters. |
| `assets/demos/` | Recorded demonstration video. |
| `assets/platform/` | Photographs of the assembled UAV platform. |
| `assets/screenshots/` | Target-detection and tracking examples. |

## Calibration and assumptions

The recovered calibration dataset contains **66 measurements spanning 5–110 cm**. The distance model combines an inverted exponential fit, a linear fit for pixel measurements below 50, and the existing correction offsets. The estimates are specific to the calibration setup; they are not general-purpose depth measurements.

The offset calculation assumes the distance estimate is depth along the optical axis, a horizontal field of view of **72 degrees**, and square pixels. It uses focal length `f = width / (2 * tan(FOV / 2))`, then computes `X = dx * distance / f` and `Y = dy * distance / f`. These offsets are relative to the camera, not world coordinates.

The original calibration resolution and radius-versus-diameter convention remain unconfirmed. The detector currently passes the target's **radius** to the distance model. Predictions outside 5–110 cm are extrapolations; nonpositive or nonfinite distance estimates are suppressed.

## Source note

The recorded demonstration predates the reconstructed interface and uses different on-screen labels. This version combines recovered project files with reconstructed tracking and calibration code. The original model binaries and full tracking module were not recovered verbatim: the included parameter files were regenerated, and the camera-relative X/Y conversion was reconstructed. The supplied detection logic, model thresholds, overlay text, font, and alignment line are preserved here.
