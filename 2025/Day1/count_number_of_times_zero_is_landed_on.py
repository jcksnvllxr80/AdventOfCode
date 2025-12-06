import re
import time

rotations = []
position = last_position = 50
search_pattern = r'^(L|R)\d+'  # start of the line --> L or R followed by a number of steps (integer)
number_of_times_zero_landed_on = 0
total_times_passed_zero = 0

def main():
  global position, last_position, number_of_times_zero_landed_on, total_times_passed_zero

  with open("2025/day1/aoc_doorlock_code.txt", "r") as file:
    rotations = file.readlines()

  for line in rotations:
    # print(line.strip())
    match = re.search(search_pattern, line.strip())

    if match:
      direction = match.group(1)
      steps = int(match.group(0)[1:])  # Extract the number of steps as an integer

      if direction == 'L':
        # print(f"Moving left by {steps} steps from position {position}")
        position -= steps
      elif direction == 'R':
        # print(f"Moving right by {steps} steps from position {position}")
        position += steps

      if position <= 0:
        extra = 1 if last_position > 0 else 0
        times_passed_zero_this_move = (abs(position) // 100) + extra
      else:
        times_passed_zero_this_move = position // 100


      total_times_passed_zero += times_passed_zero_this_move
      position %= 100

      # print(f"Current position after moving {direction}{steps}: {position} from last position {last_position}")
      # print(f"Times passed zero this move: {times_passed_zero_this_move}")

      last_position = position

      if position == 0:
        number_of_times_zero_landed_on += 1
        # print(f"Number of times zero landed on: {number_of_times_zero_landed_on}")
  
  print(f"Advent Of Code: Day 1 / Answer 1: Total number of times zero was landed on: {number_of_times_zero_landed_on}")
  print(f"Advent Of Code: Day 1 / Answer 2: Total number of times zero was passed: {total_times_passed_zero}")

if __name__ == "__main__":
    start_time = time.time()

    main()

    end_time = time.time()
    elapsed_time = end_time - start_time
    print(f"Execution time: {elapsed_time:.4f} seconds")
