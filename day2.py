"""https://adventofcode.com/2026/day/2"""

from collections import Counter
from pathlib import Path

waypoints = {
  "r": {"r": 6, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5},
  "o": {"r": 5, "o": 6, "y": 1, "g": 2, "b": 3, "v": 4},
  "y": {"r": 4, "o": 5, "y": 6, "g": 1, "b": 2, "v": 3},
  "g": {"r": 3, "o": 4, "y": 5, "g": 6, "b": 1, "v": 2},
  "b": {"r": 2, "o": 3, "y": 4, "g": 5, "b": 6, "v": 1},
  "v": {"r": 1, "o": 2, "y": 3, "g": 4, "b": 5, "v": 6}
}

input_path = Path(__file__).resolve().parent
with open(input_path.joinpath("day2.input"), encoding="utf-8") as day2_input:
  program = day2_input.read().strip()

# Part 1: Starting at a red waypoint, what distance would the program cause the robot to travel?
position = "r"
distance = 0

for waypoint in program:
  distance += waypoints[position][waypoint]
  position = waypoint

print(distance)

# Part 2: Starting at a red waypoint, what distance would the rearranged program cause the robot to travel?
waypoint_counts = Counter(program)
next_highest = {"r": "v", "o": "r", "y": "o", "g": "y", "b": "g", "v": "b"}
position = "r"
distance = 0

for _ in range(len(program)):
  if waypoint_counts[position] > 0:
    waypoint = position
  else:
    waypoint = next_highest[position]
    while waypoint_counts[waypoint] == 0:
      waypoint = next_highest[waypoint]

  waypoint_counts[waypoint] -= 1
  distance += waypoints[position][waypoint]
  position = waypoint

print(distance)
