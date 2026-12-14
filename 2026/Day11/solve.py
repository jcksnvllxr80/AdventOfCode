import re
import sys
import time

input_file = "2026/Day11/input.txt"
start_value = 2026
item_number = 2026  # part two: the program really maps a location ID to an item number
edge = 10 ** 40     # stands in for "unbounded" when tracking ranges of location IDs

instruction = re.compile(
  r"^acc = (?:acc \+ (?P<add>-?\d+)|(?P<sub>-?\d+) - acc)(?: if acc (?P<op>[<>]) (?P<limit>-?\d+))?$")

def run(program, acc=start_value):
  for line in program:
    match = instruction.match(line)
    if not match:
      raise ValueError(f"unrecognized instruction: {line}")

    # the condition is checked against acc before the instruction changes it
    if match["op"]:
      limit = int(match["limit"])
      if (match["op"] == "<" and not acc < limit) or (match["op"] == ">" and not acc > limit):
        continue

    acc = acc + int(match["add"]) if match["add"] is not None else int(match["sub"]) - acc

  return acc

def part_one(program):
  return run(program)

def count_by_result(program):
  # how many starting values end up at each acc value, kept as (low, high, count) runs;
  # each instruction only adds a few cut points, unlike tracking every starting range
  runs = [(-edge, edge, 1)]

  for line in program:
    match = instruction.match(line)
    if not match:
      raise ValueError(f"unrecognized instruction: {line}")

    moved = []
    for low, high, count in runs:
      # split by the condition, which is checked against acc itself
      if match["op"] == "<":
        limit = int(match["limit"])
        taken, kept = (low, min(high, limit - 1)), (max(low, limit), high)
      elif match["op"] == ">":
        limit = int(match["limit"])
        taken, kept = (max(low, limit + 1), high), (low, min(high, limit))
      else:
        taken, kept = (low, high), (1, 0)

      if kept[0] <= kept[1]:
        moved.append((kept[0], kept[1], count))
      if taken[0] <= taken[1]:
        if match["add"] is not None:
          shift = int(match["add"])
          moved.append((taken[0] + shift, taken[1] + shift, count))
        else:
          mirror = int(match["sub"])
          moved.append((mirror - taken[1], mirror - taken[0], count))

    # the moved and kept parts can overlap, so add their counts back together
    changes = {}
    for low, high, count in moved:
      changes[low] = changes.get(low, 0) + count
      changes[high + 1] = changes.get(high + 1, 0) - count
    runs = []
    total = 0
    points = sorted(changes)
    for point, following in zip(points, points[1:]):
      total += changes[point]
      if total:
        if runs and runs[-1][1] == point - 1 and runs[-1][2] == total:
          runs[-1] = (runs[-1][0], following - 1, total)
        else:
          runs.append((point, following - 1, total))

  return runs

def part_two(program):
  return next((count for low, high, count in count_by_result(program) if low <= item_number <= high), 0)

def main():
  path = sys.argv[1] if len(sys.argv) > 1 else input_file

  with open(path, "r") as file:
    program = [line.strip() for line in file.read().splitlines() if line.strip()]

  answer_one = part_one(program)
  answer_two = part_two(program)

  print(f"Advent Of Code: Day 11 / Answer 1: Location ID of the item: {answer_one}")
  print(f"Advent Of Code: Day 11 / Answer 2: Location IDs that produce item number {item_number}: {answer_two}")

if __name__ == "__main__":
    start_time = time.time()

    main()

    end_time = time.time()
    elapsed_time = end_time - start_time
    print(f"Execution time: {elapsed_time:.4f} seconds")
