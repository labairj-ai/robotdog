# robotdog

Custom capabilities for the [Freenove Robot Dog Kit for Raspberry Pi](https://github.com/Freenove/Freenove_Robot_Dog_Kit_for_Raspberry_Pi).

This repo contains only my own code. The Freenove vendor code is a separate
clone that lives alongside it; `vendor.py` finds it and puts its `Code/Server`
modules on the import path.

## Layout

- `vendor.py` — locates the Freenove `Code/Server` directory, adds it to
  `sys.path`, and chdirs there (the vendor code reads `point.txt` servo
  calibration and `params.json` from the working directory).
- `capabilities/` — one script per capability, each runnable standalone:
  - `patrol.py` — walk forward, turn away from obstacles using the
    ultrasonic sensor.

## Running (on the robot's Pi)

The onboard Pi has the Freenove repo at
`~/Freenove_Robot_Dog_Kit_for_Raspberry_Pi` with libraries already installed.

```sh
cd ~/robotdog
sudo python3 capabilities/patrol.py
```

Don't run capabilities while the Freenove server (`main.py`) is driving the
servos — one controller at a time.

## Per-robot state (not in git)

`point.txt` (servo calibration) and `params.json` (PCB/Pi version) belong to
the vendor clone on the robot and are intentionally not tracked here.

## License

My code: MIT (see `LICENSE`). The Freenove kit code this imports is
CC BY-NC-SA 3.0, © Freenove — non-commercial use only; it is not
redistributed in this repo.
