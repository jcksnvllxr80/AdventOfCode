"""
create list of lines in file
for each line, for each character in line,
  if character is ".", continue to next character
  if character is "@",
      call a function that takes the full array of lines, current line number, and index of character within the line and returns the 3x3 grid around it (current element should be the center here), or 2x3/3x2/2x2 if on edge
      call another function that takes the grid, and position in the grid of the current element, and returns the count of the number of surrounding "@" characters
  create a running total of the counts from the second function
print the total as the result
"""
import time

POSSIBLE_SURROUNDING_POSITIONS = [
    (-1, -1), (-1, 0), (-1, 1),
    ( 0, -1),          ( 0, 1),
    ( 1, -1), ( 1, 0), ( 1, 1)
]


def get_surrounding_items_list(paper_rolls, current_index) -> list:
    surrounding_items = []
    for dx, dy in POSSIBLE_SURROUNDING_POSITIONS:
        possible_index = (current_index[0] + dx, current_index[1] + dy)
        if 0 <= possible_index[1] < len(paper_rolls) and 0 <= possible_index[0] < len(paper_rolls[0]):
            surrounding_items.append(paper_rolls[possible_index[1]][possible_index[0]])

    # print(f"Surrounding items for {current_index}: {surrounding_items}")
    return surrounding_items


def get_total_accessible_rolls(paper_rolls: list) -> int:
    total_accessible_rolls = 0
    for row_index, line in enumerate(paper_rolls):
        for char_index, char in enumerate(line):
            current_index = (char_index, row_index)
            # print(f"Processing position ({current_index}) of {matrix_size}")
            if char == "@":
                surrounding_items = get_surrounding_items_list(paper_rolls, current_index)
                total_accessible_rolls += 1 if (surrounding_items.count("@") < 4) else 0

    return total_accessible_rolls


def move_paper_rolls(paper_rolls: list, positions: list[tuple]):
    for char_index, row_index in positions:
        line = paper_rolls[row_index]
        paper_rolls[row_index] = line[:char_index] + "." + line[char_index + 1:]


def get_total_moved_paper_rolls(paper_rolls: list) -> int:
    total_moved_rolls = 0

    i = 0
    while True:
        paper_rolls_to_move = []
        for row_index, line in enumerate(paper_rolls):
            for char_index, char in enumerate(line):
                current_index = (char_index, row_index)
                # print(f"Processing position ({current_index}) of {matrix_size}")
                if char == "@":
                    surrounding_items = get_surrounding_items_list(paper_rolls, current_index)
                    if surrounding_items.count("@") < 4:
                        paper_rolls_to_move.append(current_index)                        

        if len(paper_rolls_to_move) > 0:
            move_paper_rolls(paper_rolls, paper_rolls_to_move)
            total_moved_rolls += len(paper_rolls_to_move)
            # print(f"Moved {len(paper_rolls_to_move)} rolls this iteration. Iteration number: {i}", )
            i += 1
        else:
            break

    return total_moved_rolls


def main():
    with open("2025/Day4/paper-rolls.txt") as f:
        paper_rolls = f.read().splitlines()

    current_index = (0, 0)
    matrix_size = (len(paper_rolls), len(paper_rolls[0]))  # (rows, cols)
    print(f"Total accessible paper rolls: {get_total_accessible_rolls(paper_rolls)}")
    print(f"Total paper rolls moved by forklifts after iterating: {get_total_moved_paper_rolls(paper_rolls)}")


if __name__ == "__main__":
    start_time = time.time()

    main()

    end_time = time.time()
    elapsed_time = end_time - start_time
    print(f"Execution time: {elapsed_time:.4f} seconds")
