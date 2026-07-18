"""Obstacle-avoiding patrol.

The dog walks forward, checks the ultrasonic sensor between gait cycles,
and turns right until the path is clear whenever something is closer than
OBSTACLE_CM. Ctrl-C lays the dog down and exits.

Run on the robot:  cd ~/robotdog && sudo python3 capabilities/patrol.py
"""
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import vendor

vendor.activate()

from Control import Control
from Ultrasonic import Ultrasonic

OBSTACLE_CM = 30       # turn when something is closer than this
MAX_TURN_CYCLES = 12   # give up turning after ~a full spin and back up instead


def clear_ahead(sonic):
    # Median of 3 readings; the sensor occasionally returns junk
    readings = sorted(sonic.get_distance() for _ in range(3))
    return readings[1] >= OBSTACLE_CM


def main():
    control = Control()
    sonic = Ultrasonic()
    print("Patrolling. Ctrl-C to stop.")
    try:
        while True:
            if clear_ahead(sonic):
                control.forWard()
            else:
                control.stop()
                for _ in range(MAX_TURN_CYCLES):
                    control.turnRight()
                    if clear_ahead(sonic):
                        break
                else:
                    control.backWard()
                    control.backWard()
            time.sleep(0.05)
    except KeyboardInterrupt:
        print("\nStopping.")
        control.stop()
        control.relax(True)


if __name__ == "__main__":
    main()
