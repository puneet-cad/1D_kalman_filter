# My 1D Kalman Filter

I am a beginner, and this is my project on the Kalman filter.

## What it does

A pretend point moves in a straight line. A pretend sensor tells its position, but
it makes mistakes. The Kalman filter tries to find where the point really is.

## How it works

It repeats two steps:

1. **Predict:** guess where the point should be now.
2. **Update:** look at the sensor reading and choose a value between my guess and
   the reading.

The main line is:

    estimate = prediction + trust * (reading - prediction)

`trust` is a number from 0 to 1. It says how much to believe the sensor.

## Settings

- Steps: 50
- Speed: 1 unit per step
- Sensor noise: 4
- Movement uncertainty: 0.1
- Starting uncertainty: 100
- Random seed: 1 (so I get the same result every run)

## How to run

    pip install matplotlib
    python3 kalman.py

## Result

![Kalman filter plot](kalman_plot.png)

- Average error of the sensor readings: 2.72
- Average error of the Kalman filter: 0.95

So the filter was closer to the true position than the raw readings.

## Words I learned

- **Gaussian noise:** small mistakes happen often, big ones rarely.
- **Variance:** how unsure I am.
- **Kalman gain:** the `trust` value in my code.

## Limitations

The data is not from a real sensor, and the filter already knows the speed.