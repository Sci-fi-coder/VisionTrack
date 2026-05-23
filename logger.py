import csv
import os
from datetime import datetime

from config import LOG_FILE


class TrajectoryLogger:
    def __init__(self, log_file=LOG_FILE):
        os.makedirs(os.path.dirname(log_file), exist_ok=True)
        self.file_handle = open(log_file, "w", newline="")
        self.writer = csv.writer(self.file_handle)
        self.writer.writerow(
            ["frame_number", "object_id", "centroid_x", "centroid_y", "timestamp"]
        )

    def log(self, frame_number, objects):
        timestamp = datetime.now().isoformat()

        for object_id, (centroid_x, centroid_y) in objects.items():
            self.writer.writerow(
                [frame_number, object_id, centroid_x, centroid_y, timestamp]
            )

        self.file_handle.flush()

    def close(self):
        self.file_handle.close()
