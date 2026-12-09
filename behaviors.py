"""Behavior logic for the PiDog: a simple priority-based controller.

Each control step the robot checks its sensors in priority order and runs
the first behavior that applies:

    1. Touch      -> react to being petted
    2. Obstacle   -> back away and turn
    3. Sound      -> turn toward the sound and bark
    4. Idle       -> wander, wag tail, look around, eventually lie down
"""
import random
import time

OBSTACLE_CM = 20          # closer than this counts as an obstacle
IDLE_LIE_DOWN_S = 20      # lie down after this many quiet seconds
SOUND_COOLDOWN_S = 3      # ignore new sounds right after reacting to one


class Behaviors:
    def __init__(self, dog):
        self.dog = dog
        self.last_activity = time.time()
        self.last_sound = 0.0
        self.lying = False

    # ---- basic poses -------------------------------------------------
    def stand(self):
        self.dog.do_action("stand", speed=70)
        self.dog.wait_all_done()
        self.dog.rgb_strip.set_mode("breath", "cyan", bps=0.5)
        self.lying = False

    def lie_down(self):
        self.dog.do_action("lie", speed=60)
        self.dog.wait_all_done()
        self.dog.rgb_strip.set_mode("breath", "blue", bps=0.2)
        self.lying = True

    # ---- reactions ---------------------------------------------------
    def react_to_touch(self, touch):
        self._wake()
        self.dog.rgb_strip.set_mode("boom", "pink", bps=1)
        self.dog.speak("single_bark_1")
        self.dog.do_action("wag_tail", step_count=5, speed=90)
        if touch in ("LS", "RS"):          # slide gesture: extra happy
            self.dog.do_action("pant", step_count=2)
        self.dog.wait_all_done()
        self._mark_active()

    def avoid_obstacle(self, distance):
        self._wake()
        self.dog.rgb_strip.set_mode("bark", "red", bps=2)
        self.dog.do_action("backward", step_count=2, speed=90)
        turn = random.choice(["turn_left", "turn_right"])
        self.dog.do_action(turn, step_count=3, speed=90)
        self.dog.wait_all_done()
        self._mark_active()

    def react_to_sound(self, angle):
        now = time.time()
        if now - self.last_sound < SOUND_COOLDOWN_S:
            return
        self.last_sound = now
        self._wake()
        self.dog.rgb_strip.set_mode("breath", "yellow", bps=1.5)
        # Simple heuristic: angles 0-179 are treated as left, 180-359 as right.
        turn = "turn_left" if angle < 180 else "turn_right"
        self.dog.do_action(turn, step_count=2, speed=80)
        self.dog.speak("single_bark_2")
        self.dog.wait_all_done()
        self._mark_active()

    def idle(self):
        if self.lying:
            return
        idle_time = time.time() - self.last_activity
        if idle_time > IDLE_LIE_DOWN_S:
            self.lie_down()
            return
        roll = random.random()
        if roll < 0.04:
            self.dog.do_action("wag_tail", step_count=3)
        elif roll < 0.07:
            self.dog.head_move([[random.randint(-40, 40), 0, random.randint(-10, 20)]], speed=60)
        elif roll < 0.09:
            self.dog.do_action("forward", step_count=2, speed=70)

    # ---- main control step ------------------------------------------
    def step(self):
        touch = self.dog.dual_touch.read()
        if touch != "N":
            return self.react_to_touch(touch)

        distance = self.dog.ultrasonic.read_distance()
        if 0 < distance < OBSTACLE_CM:
            return self.avoid_obstacle(distance)

        if self.dog.ears.isdetected():
            return self.react_to_sound(self.dog.ears.read())

        self.idle()

    # ---- helpers -----------------------------------------------------
    def _wake(self):
        if self.lying:
            self.stand()

    def _mark_active(self):
        self.last_activity = time.time()

    def shutdown(self):
        self.dog.do_action("lie", speed=60)
        self.dog.wait_all_done()
        self.dog.close()
