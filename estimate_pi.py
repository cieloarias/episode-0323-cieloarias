import sys

if len(sys.argv) > 1:
    total_darts = int(sys.argv[1])
else:
    total_darts = 1000

for _ in range(total_darts):
    pass

print("Total darts:", total_darts)
