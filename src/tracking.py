"""Distance estimation and camera-relative offset calculations."""

from functools import lru_cache
from pathlib import Path

import joblib
import numpy as np

# Keep the calibration files in the repository-level models directory.
REPO_ROOT = Path(__file__).resolve().parents[1]
MODEL_DIR = REPO_ROOT / "models"


@lru_cache(maxsize=1)
def _load_models():
    exponential = joblib.load(MODEL_DIR / "exponential_pixel_distance_model.pkl")
    linear = joblib.load(MODEL_DIR / "linear_pixel_distance_model.pkl")
    return exponential, linear


def pixels_to_distance(pixel):
    """Estimate distance in centimeters from a calibrated pixel measurement."""
    pixel = float(pixel)
    if not np.isfinite(pixel) or pixel <= 0:
        raise ValueError("Pixel size must be positive and finite.")

    (a, b, c), (m, intercept) = _load_models()

    # The exponential model was less accurate for small pixel sizes.
    if pixel < 50:
        return float((pixel - intercept) / m)

    distance = -np.log((pixel - c) / a) / b

    # These offsets were chosen to reduce errors at different distances.
    if pixel > 310:
        distance += 1
    elif pixel >= 130:
        distance -= 1.5
    elif pixel >= 115:
        pass
    elif pixel >= 75:
        distance += 3
    elif pixel >= 60:
        distance += 6
    else:
        distance += 10

    return float(distance)


def calculate_distance(radius, screen_width=None, fov=72, *, use_diameter=False):
    """Retain the detector's original call signature; return centimeters.

    The regression does not use the old geometric FOV or width arguments.
    The historical calibration's radius/diameter convention is unconfirmed.
    By default the supplied radius is passed through unchanged; set
    use_diameter=True only if the calibration measurements were diameters.
    """
    pixel = 2 * radius if use_diameter else radius
    distance = pixels_to_distance(pixel)
    return distance if np.isfinite(distance) and distance > 0 else None


def calculate_offset(center, frame_width, frame_height, distance, fov=72):
    """Convert the target's pixel offset into centimeters in the camera plane."""
    # Use the horizontal FOV to find focal length in pixels. Assuming square
    # pixels, the same focal length applies to the vertical axis.
    focal_length = frame_width / (2 * np.tan(np.radians(fov) / 2))
    dx = center[0] - frame_width // 2
    dy = center[1] - frame_height // 2
    return float(dx * distance / focal_length), float(dy * distance / focal_length)
