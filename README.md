# Vibration Trend Classification and Onset Estimation

[![make.fun · u-quick-pika-95-7579-vibration-trend-classification-8b5c2a08](https://make.fun/badge/u-quick-pika-95-7579-vibration-trend-classification-8b5c2a08.svg)](https://make.fun/bounty/u-quick-pika-95-7579-vibration-trend-classification-8b5c2a08?utm_source=github&utm_medium=readme&utm_campaign=u-quick-pika-95-7579-vibration-trend-classification-8b5c2a08)
[![rank](https://make.fun/badge/u-quick-pika-95-7579-vibration-trend-classification-8b5c2a08/kyuraa-ship-it/u-quick-pika-95-7579-vibration-trend-classification-8b5c2a08/rank.svg)](https://make.fun/bounty/u-quick-pika-95-7579-vibration-trend-classification-8b5c2a08?utm_source=github&utm_medium=readme&utm_campaign=u-quick-pika-95-7579-vibration-trend-classification-8b5c2a08)
[![reward](https://make.fun/badge/u-quick-pika-95-7579-vibration-trend-classification-8b5c2a08/kyuraa-ship-it/u-quick-pika-95-7579-vibration-trend-classification-8b5c2a08/reward.svg)](https://make.fun/bounty/u-quick-pika-95-7579-vibration-trend-classification-8b5c2a08?utm_source=github&utm_medium=readme&utm_campaign=u-quick-pika-95-7579-vibration-trend-classification-8b5c2a08)

Classify an irregularly sampled vibration series and estimate when its baseline
changed. The entry works in log space: it separates low inactive (floor)
readings from operating readings, applies the insufficient-data rules (a clear
departure confined to the very end is checked against an earlier confirmed
change on the truncated series), adjusts for recurring operating levels, marks
isolated glitches, and removes daily and weekly cycles. It then fits robust
candidate models — constant, step with optional ramp, four sustained-rise
shapes (linear, quadratic, decelerating, two-stage), and spike with recovery —
ranking onsets by a redescending (Tukey) cost so brief transients cannot pull
them. A change is reported only when the fit improvement, the effect size, and
the post-change consistency all clear calibrated margins; the onset is refined
first on the full series, then on the raw readings.

## Run it

```
python3 main.py
```

Reads each `.in` JSON case from `MAKEFUN_INPUT_DIR` (default `/input`) and
writes the matching `.out` JSON answer to `MAKEFUN_OUTPUT_DIR` (default
`/output`). Python 3.13 standard library only; deterministic output.

Entered on [make.fun](https://make.fun/?ref=g0wb6g14&utm_source=github&utm_medium=readme&utm_campaign=u-quick-pika-95-7579-vibration-trend-classification-8b5c2a08)
