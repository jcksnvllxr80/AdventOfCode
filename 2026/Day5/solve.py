import re
import sys
import time

input_file = "2026/Day5/input.txt"
max_presses = 3
max_display = 9999  # part two: the screen holds at most four digits

def press(button, value):
  digits = str(value)

  if button == "oct":
    return int(oct(value)[2:])
  if button == "bksp":
    return int(digits[:-1]) if len(digits) > 1 else 0
  if button.startswith("*"):
    return value * int(button[1:])
  if button.startswith("/"):
    divisor = int(button[1:])
    return value // divisor if divisor else None
  if "->" in button:
    old, new = button.split("->")
    return int(digits.replace(old, new))
  # append: a display of 0 is replaced rather than appended to
  return int(button) if value == 0 else int(digits + button)

def reachable_values(buttons):
  seen = {0}
  frontier = {0}

  for _ in range(max_presses):
    frontier = {result for value in frontier for button in buttons
                if (result := press(button, value)) is not None}
    seen |= frontier

  return seen

def part_one(buttons):
  return sum(reachable_values(buttons))

def every_value_on_screen(buttons):
  # any number of presses, but a press that would overflow the screen does nothing
  seen = {0}
  frontier = [0]

  while frontier:
    value = frontier.pop()
    for button in buttons:
      result = press(button, value)
      if result is not None and result <= max_display and result not in seen:
        seen.add(result)
        frontier.append(result)

  return seen

def part_two(buttons):
  return sum(every_value_on_screen(buttons))

def main():
  path = sys.argv[1] if len(sys.argv) > 1 else input_file

  with open(path, "r") as file:
    buttons = re.findall(r"\[([^\]]+)\]", file.read())

  answer_one = part_one(buttons)
  answer_two = part_two(buttons)

  print(f"Advent Of Code: Day 5 / Answer 1: Sum of every number reachable in {max_presses} presses: {answer_one}")
  print(f"Advent Of Code: Day 5 / Answer 2: Sum of every number the four-digit screen can show: {answer_two}")

if __name__ == "__main__":
    start_time = time.time()

    main()

    end_time = time.time()
    elapsed_time = end_time - start_time
    print(f"Execution time: {elapsed_time:.4f} seconds")
