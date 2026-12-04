"""https://adventofcode.com/2026/day/4"""

from pathlib import Path

def reprint_barcode(barcode: str) -> int:
  for pattern_length in range(1, len(barcode) + 1):
    reprint_dict = {}

    for i, color in enumerate(barcode):
      # We want cheapest cost, so just assume ? is the same color as the previous color
      if color == "?":
        continue

      # Make sure any repeat of color matches the previous color based on pattern_length
      if reprint_dict.setdefault(i % pattern_length, color) != color:
        break
    else:
      return pattern_length

input_path = Path(__file__).resolve().parent
with open(input_path.joinpath("day4.input"), encoding="utf-8") as day4_input:
  barcodes = day4_input.read().splitlines()

# Part 1: What is the total number of required instructions?
print(sum(reprint_barcode(barcode) for barcode in barcodes))

# Part 2: What is the fewest number of instructions required to reprint the single giant barcode?
print(reprint_barcode("".join(barcodes)))
