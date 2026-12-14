# The Funniest Excuse You Overslept With

[![The Funniest Excuse You Overslept With](https://make.fun/badge/u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7)
[![Rank](https://make.fun/badge/u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7/tranquilnaturevista-code/gym-clothes-recovery-day/rank.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7)
[![Reward](https://make.fun/badge/u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7/tranquilnaturevista-code/gym-clothes-recovery-day/reward.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7)

Entry for the [make.fun bounty "The Funniest Excuse You Overslept With"](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7) ($2, 5 paid places, free to enter).

## What it does

`main.py` writes one original one-line excuse for oversleeping to
`/output/entry.txt`:

> I slept in my gym clothes to save ten minutes; my body logged it as a workout and scheduled a recovery day.

Sleeping in gym clothes to save ten minutes in the morning is a real
efficiency hack. The twist: the body takes the outfit at face value,
logs the night as a workout, and schedules the recovery day workouts
require — so oversleeping is not laziness, it is following the
training plan. No alarm, snooze button, cat, or blanket-hostage
negotiation: those excuses have been heard twice already.

## Run

```sh
python3 main.py   # writes /output/entry.txt (or $OUTPUT_DIR/entry.txt)
```

Deterministic: the same line on every run. The output is 107
characters of UTF-8 text (107 bytes, plain ASCII), within the 1–120
character gate, on a single line.
