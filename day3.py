"""https://adventofcode.com/2026/day/3"""

from pathlib import Path

input_path = Path(__file__).resolve().parent
with open(input_path.joinpath("day3.input"), encoding="utf-8") as day3_input:
  grid = day3_input.read().splitlines()

height = len(grid)
width = len(grid[0]) if height > 0 else 0

# Convert to bitmasks for efficient processing
row_masks = [int(row.replace("#", "1").replace(".", "0"), 2) for row in grid]

# Part 1: How many squares does the map contain?
count = 0

for y, top in enumerate(row_masks):
  for side_length in range(1, min(height - y, width)):
    common = top & row_masks[y + side_length]
    count += (common & (common >> side_length)).bit_count()

print(count)

# Part 2: Allowing for rotated squares, how many squares does the map contain?
count = 0
limit = min(height, width)

for a in range(1, limit):
  # Rotate the grid by shifting each row to the left by 'a' positions
  shifted = [row << a for row in row_masks]

  for b in range(limit - a):
    for y in range(height - a - b):
      upper = row_masks[y] & shifted[y + b]
      lower = row_masks[y + a] & shifted[y + a + b]
      count += (upper & (lower >> b)).bit_count()

print(count)
