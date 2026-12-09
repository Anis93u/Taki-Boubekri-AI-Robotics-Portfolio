# Results

`sample_run.txt` is the real output of a 30-second simulated run:

```bash
python3 code/main.py --simulate --duration 30 --seed 3
```

It shows all four behaviors firing: touch reactions (pink LEDs, bark, tail wag), obstacle avoidance (red LEDs, back up, turn), sound reactions (yellow LEDs, turn, bark) and idle actions. The `--seed` flag makes the run repeatable.
