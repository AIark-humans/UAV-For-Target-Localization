import cv2 as cv
from imageprocessing import build_red_mask, improve_guess, circle_clumps
from tracking import calculate_offset

FOV_DEG = 72


def process_frame(frame):
    mask = improve_guess(build_red_mask(frame))
    result = cv.bitwise_and(frame, frame, mask=mask)
    result, center, radius, distance = circle_clumps(mask, result, fov_deg=FOV_DEG)

    h, w = result.shape[:2]
    screen_center = (w // 2, h // 2)
    cv.circle(result, screen_center, 10, (0, 255, 0), -1)

    if center is not None:
        # Draw the steering / alignment line from the detected target to the
        # green reference dot at the center of the screen.
        cv.line(result, center, screen_center, (0, 255, 0), 2)

    if center is not None and distance is not None:
        dx, dy = calculate_offset(center, w, h, distance, FOV_DEG)
        cv.putText(result, f"Distance: {distance:.1f} cm", (10, 30),
                   cv.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
        cv.putText(result, f"Offset: ({dx:.1f}, {dy:.1f}) cm", (10, 65),
                   cv.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

    return result


def main():
    cap = cv.VideoCapture(0)
    if not cap.isOpened():
        cap.release()
        raise RuntimeError("Could not open camera 0")

    try:
        while True:
            ret, frame = cap.read()
            if not ret:
                break

            result = process_frame(frame)
            cv.imshow("frame", frame)
            cv.imshow("results", result)

            if cv.waitKey(100) & 0xFF == ord("q"):
                break
    finally:
        cap.release()
        cv.destroyAllWindows()


if __name__ == "__main__":
    main()
