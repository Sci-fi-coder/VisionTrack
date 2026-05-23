# VisionTrack — Real-Time Multi-Object Tracking

Python | OpenCV | NumPy | SciPy

## Overview

VisionTrack is a real-time multi-object tracking project built with OpenCV. It uses contour-based detection from background subtraction, preserves object identities with centroid tracking, visualises trajectory trails, and logs coordinates to CSV for later analysis.

## Demo

Add demo.gif here

## Features

- Real-time multi-object detection via background subtraction (MOG2)
- Centroid-based identity tracking with persistence across 20-frame occlusions
- Colour-coded trajectory trails per object
- Live HUD with FPS, frame count, and active object count
- CSV coordinate logging to logs/tracks.csv
- Fully tunable via config.py — no hardcoded values

## Project Structure

```text
VisionTrack/
|-- main.py             # Runs webcam capture, foreground extraction, tracking, display, and logging
|-- tracker.py          # CentroidTracker class for object identity assignment and persistence
|-- visualiser.py       # Draws object IDs, centroid markers, trajectory trails, and visual overlays
|-- logger.py           # TrajectoryLogger class for writing tracked coordinates to CSV
|-- config.py           # Central configuration for detection, tracking, logging, and display behavior
|-- requirements.txt    # Python dependencies required to run the project
`-- logs/
    `-- .gitkeep        # Keeps the logs directory in version control
```

## Setup & Run

```bash
pip install -r requirements.txt
python main.py
```

Press Q or close the window to exit.

## Configuration

| Variable | Default Value | Controls |
| --- | --- | --- |
| `MIN_CONTOUR_AREA` | `4000` | Minimum contour area required for a detected blob to be tracked |
| `MAX_DISAPPEARED` | `20` | Number of frames an object can disappear before being deregistered |
| `BLUR_KERNEL` | `(31, 31)` | Gaussian blur kernel used to smooth the foreground mask |
| `THRESHOLD_VALUE` | `50` | Threshold value used to convert the foreground mask into a binary mask |
| `TRAJECTORY_LENGTH` | `60` | Maximum number of past centroids retained per object for trajectory drawing |
| `LOG_FILE` | `"logs/tracks.csv"` | CSV output path for tracked object coordinates |
| `MAX_DISTANCE` | `120` | Maximum centroid distance allowed when matching detections to existing objects |

## Architecture

VisionTrack uses a decoupled design where tracking, logging, and visualisation are independent modules. `CentroidTracker` manages object identity and disappearance logic, `TrajectoryLogger` handles CSV output, and `visualiser.py` renders tracks and object labels. This separation keeps the webcam and contour detection pipeline in `main.py` easy to replace, making it straightforward to swap in a YOLO detector or another detection backend in place of contour detection.

## Future Improvements

- YOLO/SSD deep learning detector integration
- Re-ID using appearance features (colour histogram / embeddings)
- Multi-camera support
