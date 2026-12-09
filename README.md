# PiDog Robot: Autonomous Behavior Controller

A Python controller that makes a SunFounder PiDog (Raspberry Pi robot dog) sense its surroundings and react on its own, with a **simulation mode** so the code runs on any computer.

## Problem
Most beginner robot projects replay fixed scripts. The goal was a robot dog that reads its sensors and decides what to do: react to petting, avoid obstacles, turn toward sounds, and settle down when nothing is happening.

## Approach
The controller is a **priority-based behavior system**. Every 0.1 seconds it reads the sensors and runs the first behavior that applies:

```mermaid
flowchart TD
    A[Read sensors] --> B{Touched?}
    B -- yes --> B1[Happy: pink LEDs, bark, wag tail]
    B -- no --> C{Obstacle under 20 cm?}
    C -- yes --> C1[Back up and turn away]
    C -- no --> D{Sound detected?}
    D -- yes --> D1[Turn toward sound and bark]
    D -- no --> E[Idle: wag, look around, wander, lie down after 20 s]
```

| Priority | Sensor | Behavior |
|---|---|---|
| 1 | Dual touch | Bark, wag tail, pant on slide gestures |
| 2 | Ultrasonic | Back up two steps, turn left or right |
| 3 | Sound direction | Turn toward the sound, bark (3 s cooldown) |
| 4 | None | Random idle actions, lies down after 20 s of inactivity |

**Files**
- `code/main.py`: entry point, command-line options, main loop
- `code/behaviors.py`: all behavior logic
- `code/mock_dog.py`: simulated robot for testing without hardware

## Results
- All four behaviors run correctly in simulation. See [`results/sample_run.txt`](results/sample_run.txt), the real output of a 30-second run.
- The robot shuts down safely (lies down, releases hardware) on Ctrl+C.
- Simulation mode makes the project reproducible for anyone, even without the kit.

## How to Run

**Anywhere (simulation, no robot needed):**
```bash
git clone https://github.com/Anis93u/Taki-Boubekri-AI-Robotics-Portfolio.git
cd Taki-Boubekri-AI-Robotics-Portfolio/code
python3 main.py --simulate --duration 15 --seed 1
```

**On the PiDog (Raspberry Pi):** install the SunFounder library (see [`docs/hardware_setup.md`](docs/hardware_setup.md)), then:
```bash
python3 main.py
```

| Option | Meaning |
|---|---|
| `--simulate` | Run without hardware |
| `--duration N` | Stop after N seconds (default: run until Ctrl+C) |
| `--seed N` | Repeatable simulation |

Requires Python 3.8+. See `requirements.txt` for library installation.

## Data Access
No dataset is used. All input comes from the robot's onboard sensors (or the simulator).

## What I Learned / Next Steps
- Connecting Python code to physical sensors and actuators
- Designing a priority-based behavior system and keeping hardware code separate from logic so it can be tested in simulation
- **Next:** add the camera with computer vision (face and object recognition), and replace the rule-based controller with a learned behavior model

## Contact
[GitHub](https://github.com/Anis93u) | [LinkedIn](https://www.linkedin.com/in/taki-boubekri-b35953310/)
