"""PiDog autonomous behavior controller.

Usage:
    python3 main.py                 # run on the real robot
    python3 main.py --simulate      # run in simulation (no hardware needed)
    python3 main.py --simulate --duration 15 --seed 1
"""
import argparse
import random
import time

from behaviors import Behaviors


def make_dog(simulate):
    if simulate:
        from mock_dog import MockPidog
        return MockPidog()
    from pidog import Pidog      # SunFounder library, installed on the Raspberry Pi
    return Pidog()


def main():
    parser = argparse.ArgumentParser(description="PiDog autonomous behavior controller")
    parser.add_argument("--simulate", action="store_true", help="run without the robot")
    parser.add_argument("--duration", type=float, default=0, help="stop after N seconds (0 = run until Ctrl+C)")
    parser.add_argument("--seed", type=int, default=None, help="random seed for repeatable simulation")
    args = parser.parse_args()

    if args.seed is not None:
        random.seed(args.seed)

    dog = make_dog(args.simulate)
    brain = Behaviors(dog)
    start = time.time()
    try:
        brain.stand()
        while not args.duration or time.time() - start < args.duration:
            brain.step()
            time.sleep(0.1)
    except KeyboardInterrupt:
        print("\nStopping...")
    finally:
        brain.shutdown()


if __name__ == "__main__":
    main()
