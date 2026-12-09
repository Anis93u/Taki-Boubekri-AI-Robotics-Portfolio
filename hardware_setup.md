# Hardware Setup

**Robot:** SunFounder PiDog (Raspberry Pi quadruped robot dog)

| Component | Used for |
|---|---|
| Raspberry Pi (4B recommended) | Runs the Python controller |
| Ultrasonic sensor | Obstacle detection (distance in cm) |
| Dual touch sensor | Detects petting and slide gestures on the head |
| Sound direction sensor | Detects sound and its direction |
| RGB LED strip | Shows the robot's "mood" |
| 12 servos + speaker | Movement, tail, head and barking |

## Setup steps
1. Assemble the kit following the official SunFounder PiDog guide.
2. Flash Raspberry Pi OS and connect the Pi to Wi-Fi.
3. Install the library:
   ```bash
   git clone https://github.com/sunfounder/pidog.git
   cd pidog && sudo python3 setup.py install
   ```
4. Run the controller from this project: `python3 code/main.py`

## Safety notes
- Place the robot on a flat surface before starting.
- Press Ctrl+C to stop. The robot lies down safely on exit.
