import cv2 as cv
import numpy as np
from tracking import calculate_distance

# Red wraps around the ends of OpenCV's 0-179 hue scale, so we need two ranges.
RED_LOW_1 = np.array([0, 100, 20])
RED_HIGH_1 = np.array([10, 255, 255])
RED_LOW_2 = np.array([160, 100, 20])
RED_HIGH_2 = np.array([180, 255, 255])


def build_red_mask(frame):
    """Return a binary (0/255) mask of red-ish pixels in a BGR frame."""
    hsv = cv.cvtColor(frame, cv.COLOR_BGR2HSV)
    mask = cv.inRange(hsv, RED_LOW_1, RED_HIGH_1) | cv.inRange(hsv, RED_LOW_2, RED_HIGH_2)
    return mask


def find_center(mask):
    """
    Centroid of the white pixels in a mask, plus a 'confidence' = fraction of
    the image that is white. Returns ((cx, cy) or None, confidence).
    """
    total_pixels = mask.shape[0] * mask.shape[1]
    confidence = cv.countNonZero(mask) / total_pixels

    m = cv.moments(mask, binaryImage=True)
    if m["m00"] != 0:
        return (int(m["m10"] / m["m00"]), int(m["m01"] / m["m00"])), confidence
    return None, confidence


def improve_guess(mask, kernel_size=5):
    """
    Clean up a mask. This replaces the original per-pixel neighbour counting
    (which was slow in pure Python and only ever touched the last pixel).

    - Opening (erode then dilate) removes small speckles.
    - Closing (dilate then erode) fills small holes, e.g. the pinholes
      inside the pad.
    """
    kernel = cv.getStructuringElement(cv.MORPH_ELLIPSE, (kernel_size, kernel_size))
    mask = cv.morphologyEx(mask, cv.MORPH_OPEN, kernel)
    mask = cv.morphologyEx(mask, cv.MORPH_CLOSE, kernel)
    return mask


def circle_clumps(mask, frame, min_area=50, min_fill_ratio=0.70,
                  color=(0, 255, 0), thickness=2, fov_deg=72):
    """
    Find solid, roughly circular blobs in `mask`, draw the best one on `frame`,
    and return (frame, center, radius, distance).

    Every contour's values live in their own local variables, so a rejected
    contour can never overwrite the values of an accepted one (the bug that
    made the printed radius disagree with the drawn circle).
    """
    contours, _ = cv.findContours(mask, cv.RETR_EXTERNAL, cv.CHAIN_APPROX_SIMPLE)

    clumps = []
    for cnt in contours:
        area = cv.contourArea(cnt)
        if area < min_area:
            continue  # too small, likely noise

        (x, y), r = cv.minEnclosingCircle(cnt)
        if r <= 0:
            continue

        fill_ratio = area / (np.pi * r ** 2)
        if fill_ratio < min_fill_ratio:
            continue  # sparse or irregular, not a solid clump

        clumps.append({
            "center": (int(x), int(y)),
            "radius": int(r),
            "area": area,
            "fill_ratio": fill_ratio,
        })

    center = radius = distance = None
    if clumps:
        best = max(clumps, key=lambda c: c["area"])  # largest accepted blob
        center, radius = best["center"], best["radius"]
        cv.circle(frame, center, radius, color, thickness)
        distance = calculate_distance(radius, frame.shape[1], fov_deg)

    return frame, center, radius, distance
