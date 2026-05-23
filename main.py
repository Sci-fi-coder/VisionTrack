import time

import cv2

from config import *
from logger import TrajectoryLogger
from tracker import CentroidTracker
from visualiser import draw_tracks


def main():
    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        print("Error: Could not open webcam.")
        return

    background_subtractor = cv2.createBackgroundSubtractorMOG2(
        history=200, varThreshold=50, detectShadows=False
    )
    tracker = CentroidTracker()
    logger = TrajectoryLogger()
    frame_counter = 0
    last_time = time.time()

    try:
        while True:
            ret, frame = cap.read()

            if not ret:
                break

            current_time = time.time()
            elapsed_time = current_time - last_time
            fps = 1 / elapsed_time if elapsed_time > 0 else 0
            last_time = current_time

            fg_mask = background_subtractor.apply(frame)
            open_kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (5, 5))
            close_kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (15, 15))
            opened_mask = cv2.morphologyEx(fg_mask, cv2.MORPH_OPEN, open_kernel)
            closed_mask = cv2.morphologyEx(opened_mask, cv2.MORPH_CLOSE, close_kernel)
            blurred = cv2.GaussianBlur(closed_mask, BLUR_KERNEL, 0)
            _, binary_mask = cv2.threshold(
                blurred, THRESHOLD_VALUE, 255, cv2.THRESH_BINARY
            )

            contours, _ = cv2.findContours(
                binary_mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE
            )

            centroids = []
            for contour in contours:
                if cv2.contourArea(contour) < MIN_CONTOUR_AREA:
                    continue

                moments = cv2.moments(contour)
                if moments["m00"] == 0:
                    continue

                centroid_x = int(moments["m10"] / moments["m00"])
                centroid_y = int(moments["m01"] / moments["m00"])
                centroids.append((centroid_x, centroid_y))

            tracker.update(centroids)
            frame = draw_tracks(frame, tracker)

            hud_text = (
                f"VisionTrack | Objects: {len(tracker.objects)} | "
                f"Frame: {frame_counter} | FPS: {fps:.1f}"
            )
            hud_size, hud_baseline = cv2.getTextSize(
                hud_text, cv2.FONT_HERSHEY_SIMPLEX, 0.6, 2
            )
            hud_width, hud_height = hud_size
            overlay = frame.copy()
            cv2.rectangle(
                overlay,
                (10, 10),
                (30 + hud_width, 28 + hud_height + hud_baseline),
                (0, 0, 0),
                -1,
            )
            cv2.addWeighted(overlay, 0.4, frame, 0.6, 0, frame)
            cv2.putText(
                frame,
                hud_text,
                (20, 35),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (255, 255, 255),
                2,
            )

            cv2.imshow("VisionTrack", frame)

            logger.log(frame_counter, tracker.objects)
            frame_counter += 1

            if cv2.waitKey(1) & 0xFF == ord("q") or cv2.getWindowProperty(
                "VisionTrack", cv2.WND_PROP_VISIBLE
            ) < 1:
                break
    finally:
        logger.close()
        cap.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
