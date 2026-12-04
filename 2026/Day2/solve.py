import sys
import time
from collections import Counter

input_file = "2026/Day2/input.txt"
waypoint_colors = "roygbv"  # repeating waypoint pattern; robot starts on red

def travel_distance(program):
  position = 0  # index into waypoint_colors of the robot's current waypoint
  total = 0

  for color in program:
    target = waypoint_colors.index(color)
    # always moves at least 1 step, so a same-color instruction travels a full cycle of 6
    step = (target - position - 1) % len(waypoint_colors) + 1
    total += step
    position = target

  return total

def greedy_travel_distance(program):
  remaining = Counter(program)
  position = 0
  total = 0

  for _ in range(len(program)):
    # pick whichever remaining color sends the robot furthest from where it is now
    color = max((c for c in remaining if remaining[c] > 0),
                key=lambda c: (waypoint_colors.index(c) - position - 1) % len(waypoint_colors))
    remaining[color] -= 1
    target = waypoint_colors.index(color)
    total += (target - position - 1) % len(waypoint_colors) + 1
    position = target

  return total

def main():
  path = sys.argv[1] if len(sys.argv) > 1 else input_file

  with open(path, "r") as file:
    program = "".join(file.read().split())

  part_one = travel_distance(program)
  part_two = greedy_travel_distance(program)

  print(f"Advent Of Code: Day 2 / Answer 1: Total distance traveled by the robot: {part_one}")
  print(f"Advent Of Code: Day 2 / Answer 2: Total distance traveled with the rearranged program: {part_two}")

if __name__ == "__main__":
    start_time = time.time()

    main()

    end_time = time.time()
    elapsed_time = end_time - start_time
    print(f"Execution time: {elapsed_time:.4f} seconds")
