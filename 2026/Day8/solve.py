import sys
import time
from math import isqrt

input_file = "2026/Day8/input.txt"
start_shift = 100000000000000  # part two: the security protocol moved the password start

def parse(text):
  values = {}
  for line in text.splitlines():
    if ":" in line:
      key, value = line.split(":", 1)
      values[key.strip().lower()] = value.strip()
  return values["seed"], int(values["password start"]), int(values["password length"])

def letter_at(seed, position):
  # step n appends letters n..2n-1 reversed, so after step n the string has
  # len(seed) + n(n+1)/2 letters; walk each position back to where it was copied from
  while position > len(seed):
    # smallest step whose appended letters reach this position: step(step+1)/2 >= position - len(seed)
    added = position - len(seed)
    step = (isqrt(8 * added + 1) - 1) // 2
    while step * (step + 1) // 2 < added:
      step += 1
    length_before = len(seed) + (step - 1) * step // 2
    offset = position - length_before - 1
    position = 2 * step - 1 - offset

  return seed[position - 1]

def part_one(seed, start, length):
  return "".join(letter_at(seed, position) for position in range(start, start + length))

def part_two(seed, start, length):
  return part_one(seed, start + start_shift, length)

def main():
  path = sys.argv[1] if len(sys.argv) > 1 else input_file

  with open(path, "r") as file:
    seed, start, length = parse(file.read())

  answer_one = part_one(seed, start, length)
  answer_two = part_two(seed, start, length)

  print(f"Advent Of Code: Day 8 / Answer 1: The password is: {answer_one}")
  print(f"Advent Of Code: Day 8 / Answer 2: The password with the new start is: {answer_two}")

if __name__ == "__main__":
    start_time = time.time()

    main()

    end_time = time.time()
    elapsed_time = end_time - start_time
    print(f"Execution time: {elapsed_time:.4f} seconds")
