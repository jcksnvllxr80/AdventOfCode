import sys
import time

input_file = "2026/Day3/input.txt"
tree = "#"

def count_squares(grid):
  trees = {(row, col) for row, line in enumerate(grid) for col, cell in enumerate(line) if cell == tree}
  count = 0

  # treat each tree as the top-left corner and try every side length that fits
  for row, col in trees:
    for side in range(1, len(grid)):
      if (row, col + side) in trees and (row + side, col) in trees and (row + side, col + side) in trees:
        count += 1

  return count

def count_rotated_squares(grid):
  trees = {(row, col) for row, line in enumerate(grid) for col, cell in enumerate(line) if cell == tree}
  count = 0

  # every square has exactly one side whose vector (d_row, d_col) has d_col > 0 and d_row >= 0,
  # so using only those sides counts each square once, at any rotation
  for row, col in trees:
    for other_row, other_col in trees:
      d_row, d_col = other_row - row, other_col - col
      if d_col <= 0 or d_row < 0:
        continue
      # turn the side 90 degrees to find the other two corners
      if (row + d_col, col - d_row) in trees and (other_row + d_col, other_col - d_row) in trees:
        count += 1

  return count

def main():
  path = sys.argv[1] if len(sys.argv) > 1 else input_file

  with open(path, "r") as file:
    grid = [line for line in file.read().splitlines() if line]

  part_one = count_squares(grid)
  part_two = count_rotated_squares(grid)

  print(f"Advent Of Code: Day 3 / Answer 1: Number of tree squares in the map: {part_one}")
  print(f"Advent Of Code: Day 3 / Answer 2: Number of tree squares at any rotation: {part_two}")

if __name__ == "__main__":
    start_time = time.time()

    main()

    end_time = time.time()
    elapsed_time = end_time - start_time
    print(f"Execution time: {elapsed_time:.4f} seconds")
