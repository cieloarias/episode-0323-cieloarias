# Pi Estimator

This program estimates the value of pi by simulating random dart throws.

It generates random coordinate points inside a square from -1 to 1 on both axes.
If a point lands inside the unit circle, it is counted as a hit.

The estimate of pi is computed using:

pi ≈ 4 × (points inside circle / total points)

## Running the program

python3 estimate_pi.py 1000