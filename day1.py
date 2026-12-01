"""https://adventofcode.com/2026/day/1"""

from collections import Counter
from math import prod
from pathlib import Path

with open(f"{Path(__file__).resolve().parent}\\day1.input", encoding="utf-8") as day1_input:
  id_list = [int(line) for line in day1_input.readlines()]

id_counts = Counter(id_list)
most_common = id_counts.most_common()
if len(most_common) < 3:
  raise ValueError("Not enough unique IDs in the input file.")

# Part 1: Product of the three most common IDs
print(prod(id for id, _ in most_common[:3]))

# Part 2: Product of the three least common IDs
print(prod(id for id, _ in most_common[-3:]))
