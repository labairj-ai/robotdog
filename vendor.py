"""Locate the Freenove Robot Dog vendor code and make it importable.

The Freenove repo is NOT vendored here (it stays a separate clone).
Call vendor.activate() before importing any vendor module (Control,
Ultrasonic, Servo, Led, Buzzer, ...).
"""
import os
import sys

SERVER_DIRS = [
    # pi8 (the robot's onboard Pi)
    os.path.expanduser("~/Freenove_Robot_Dog_Kit_for_Raspberry_Pi/Code/Server"),
    # Mac reference copy
    os.path.expanduser("~/Desktop/robotdogkit/Freenove_Robot_Dog_Kit_for_Raspberry_Pi-master/Code/Server"),
]


def activate():
    for d in SERVER_DIRS:
        if os.path.isdir(d):
            sys.path.insert(0, d)
            # Vendor code reads point.txt (servo calibration) and params.json
            # from the current working directory.
            os.chdir(d)
            return d
    raise RuntimeError(
        "Freenove Code/Server directory not found; looked in:\n  "
        + "\n  ".join(SERVER_DIRS)
    )
