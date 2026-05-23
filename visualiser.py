import cv2


PALETTE = [
    (255, 0, 0),
    (0, 255, 0),
    (0, 0, 255),
    (255, 255, 0),
    (255, 0, 255),
    (0, 255, 255),
    (128, 0, 255),
    (255, 128, 0),
    (0, 128, 255),
    (128, 255, 0),
]


def _draw_filled_rounded_rectangle(frame, top_left, bottom_right, color, radius=6):
    x1, y1 = top_left
    x2, y2 = bottom_right
    radius = min(radius, max(0, (x2 - x1) // 2), max(0, (y2 - y1) // 2))

    cv2.rectangle(frame, (x1 + radius, y1), (x2 - radius, y2), color, -1)
    cv2.rectangle(frame, (x1, y1 + radius), (x2, y2 - radius), color, -1)
    cv2.circle(frame, (x1 + radius, y1 + radius), radius, color, -1)
    cv2.circle(frame, (x2 - radius, y1 + radius), radius, color, -1)
    cv2.circle(frame, (x1 + radius, y2 - radius), radius, color, -1)
    cv2.circle(frame, (x2 - radius, y2 - radius), radius, color, -1)


def draw_tracks(frame, tracker):
    for object_id, history in tracker.history.items():
        if len(history) < 2:
            continue

        color = PALETTE[object_id % len(PALETTE)]
        recent_start = max(1, len(history) - 5)

        for index in range(1, len(history)):
            thickness = 2 if index >= recent_start else 1
            cv2.line(frame, history[index - 1], history[index], color, thickness)

    for object_id, centroid in tracker.objects.items():
        color = PALETTE[object_id % len(PALETTE)]
        x, y = centroid
        label = str(object_id)
        font = cv2.FONT_HERSHEY_SIMPLEX
        font_scale = 0.5
        font_thickness = 2
        text_size, baseline = cv2.getTextSize(label, font, font_scale, font_thickness)
        text_width, text_height = text_size
        label_x = x
        label_y = y - 12
        padding = 5
        top_left = (label_x - padding, label_y - text_height - padding)
        bottom_right = (
            label_x + text_width + padding,
            label_y + baseline + padding,
        )

        _draw_filled_rounded_rectangle(frame, top_left, bottom_right, color)
        cv2.circle(frame, (x, y), 9, (255, 255, 255), -1)
        cv2.circle(frame, (x, y), 6, color, -1)
        cv2.putText(
            frame,
            label,
            (label_x, label_y),
            font,
            font_scale,
            (255, 255, 255),
            font_thickness,
        )

    return frame
