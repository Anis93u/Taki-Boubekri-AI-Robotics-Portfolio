"""Simulated PiDog so the project runs on any computer (no robot needed).

It mimics the small part of the SunFounder `pidog` API that this project uses
and prints what the real robot would do.
"""
import random


class _Ultrasonic:
    def read_distance(self):
        # Mostly open space, sometimes an obstacle appears close by.
        return random.choices([85, 70, 60, 120, 15], weights=[25, 25, 25, 20, 5])[0]


class _DualTouch:
    def read(self):
        # 'N' = nothing, 'L'/'R' = touched, 'LS'/'RS' = slide gestures
        return random.choices(["N", "L", "R", "LS", "RS"], weights=[95, 2, 2, 1, 1])[0]


class _Ears:
    def isdetected(self):
        return random.random() < 0.08

    def read(self):
        return random.randint(0, 359)


class _RGB:
    def set_mode(self, style, color, bps=1, brightness=1):
        print(f"  [LED] {style} / {color}")


class MockPidog:
    def __init__(self):
        self.ultrasonic = _Ultrasonic()
        self.dual_touch = _DualTouch()
        self.ears = _Ears()
        self.rgb_strip = _RGB()
        print("[SIM] Simulated PiDog ready")

    def do_action(self, name, step_count=1, speed=50):
        print(f"  [ACTION] {name} x{step_count} (speed {speed})")

    def head_move(self, angles, immediately=True, speed=50):
        print(f"  [HEAD] {angles}")

    def speak(self, name, volume=100):
        print(f"  [SOUND] {name}")

    def wait_all_done(self):
        pass

    def close(self):
        print("[SIM] Robot shut down")
