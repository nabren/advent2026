"""https://adventofcode.com/2026/day/1"""

from collections import Counter
from math import prod
from pathlib import Path

input_path = Path(__file__).resolve().parent
with open(input_path.joinpath("day1.input"), encoding="utf-8") as day1_input:
  id_counts = Counter(int(line) for line in day1_input)

if len(id_counts) < 3:
  raise ValueError("Not enough unique IDs in the input file.")

most_common = id_counts.most_common()

# Part 1: Product of the three most common IDs
print(prod(id for id, _ in most_common[:3]))

# Part 2: Product of the three least common IDs
print(prod(id for id, _ in most_common[-3:]))
