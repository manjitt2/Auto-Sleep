Project: Presence-Aware Auto-Sleep

This Python script is a simple, smart solution that uses your webcam to detect user presence. If the user leaves the screen for a set amount of time, the script automatically executes the system sleep command.
Goal: Reduce energy consumption, maintain privacy, and automatically manage your PC's power state based on actual activity.

Key Features

Real-Time Detection: Uses OpenCV (Haar Cascades) for efficient face detection.
Cross-Platform: Works out-of-the-box on Windows, macOS, and Linux.
Highly Reliable: Ensures the system sleep command is correct for the detected OS.
Clear Feedback: Displays a visible countdown on the screen before the PC sleeps.

Setup Guide

1. Install Dependencies
In your project environment, install the required libraries:
code
Bash
pip install opencv-python numpy

3. Get the Face Model
The script needs the model file to identify faces.
Required File: haarcascade_frontalface_default.xml
Placement: This file must be downloaded and placed in the same directory as detect.py.

How to Run
Confirm your webcam is not being used by any other application.
Run the script from your terminal:
code

Bash
python detect.py
The camera feed window will open. If no face is detected for the duration of the delay, the system will enter sleep mode.

Configuration
To change the delay, open detect.py and modify the SLEEP_DELAY variable:
code

Python
# The duration (in seconds) the person must be absent before sleeping
SLEEP_DELAY = 10
