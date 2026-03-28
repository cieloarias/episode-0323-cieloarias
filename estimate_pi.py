import sys
import random

if len(sys.argv) > 1:
    total_darts = int(sys.argv[1])
else:
    total_darts = 1000

inside_circle = 0

for _ in range(total_darts):
    x = random.uniform(-1, 1)
    y = random.uniform(-1, 1)

    if x**2 + y**2 <= 1:
        inside_circle += 1

pi_estimate = 4 * (inside_circle / total_darts)

print("Total darts:", total_darts)
print("Inside circle:", inside_circle)
print("Estimated pi:", pi_estimate)
