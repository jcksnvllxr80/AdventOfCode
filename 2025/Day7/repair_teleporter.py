"""
    PART 1:
        1. read the file into lines
        2. find the start index (where the S exists on line of index 0) and create a tachyon_splitter_positions set and a number_of_splits int counter
        3. iterate the lines of the tachyon manifold schematic starting at index 1 through the end
        4. check each index in the tachyon_splitter_positions set found from the previous lines and check to see if a tachyon splitter is present in that position on the current line
        5. create a new set, added_indices, to keep track of added indices until the end of the current line
        6. if a tachyon splitter is found at one of the indices, pop the current index and add the index to the left and to the right of the current index to the added_indices set (deduping occurs naturally with sets), and add 1 to the number_of_splits counter
        7. after all indices for the current line have been processed, add the indices from the added_indices set to the main set of indices
        8. after all lines have been processed, print the total number of splits that occurred
    PART 2:
        in PART 1's loop, also keep track of how many beams are going through each index and sum them up at the end
"""
import time

STARTING_CHAR = 'S'

def main():
    with open("2025/Day7/tachyon-manifold-diagram.txt", "r") as file:
        diagram_lines = file.readlines()

    number_of_splits = 0
    start_col = diagram_lines[0].find(STARTING_CHAR)
    tachyon_splitter_positions = [start_col]
    width = len(diagram_lines[0])
    ways = [0] * width
    ways[start_col] = 1

    for diagram_line in diagram_lines[1:]:
        # print(f"Checking line: {diagram_line.strip()} for {len(tachyon_splitter_positions)} tachyon splitter positions: {tachyon_splitter_positions}")
        added_indices = set()
        positions_to_remove = set()
        next_ways = [0] * width

        for tachyon_splitter_position in tachyon_splitter_positions:
            # print(f"  Checking position {tachyon_splitter_position}")
            if diagram_line[tachyon_splitter_position] == '^':
                # print(f"  Tachyon splitter found at position {tachyon_splitter_position}")
                positions_to_remove.add(tachyon_splitter_position)
                number_of_splits += 1
                added_indices.add(tachyon_splitter_position - 1)
                added_indices.add(tachyon_splitter_position + 1)

        for position in positions_to_remove:
            tachyon_splitter_positions.remove(position)
        for added_index in added_indices:
            if added_index not in tachyon_splitter_positions:
                tachyon_splitter_positions.append(added_index)

        # Part 2 DP propagation across all columns that currently have ways
        # AI wrote this part. I couldn't solve it in a reasonable amount of time
        for c, k in enumerate(ways):
            if k == 0:
                continue
            if diagram_line[c] == '^':
                if c - 1 >= 0:
                    next_ways[c - 1] += k
                if c + 1 < width:
                    next_ways[c + 1] += k
            else:
                next_ways[c] += k

        ways = next_ways

    print(f"Total number of tachyon splits: {number_of_splits}")
    print(f"Total number of tachyon timelines: {sum(ways)}")

if __name__ == "__main__":
    start_time = time.time()

    main()

    end_time = time.time()
    elapsed_time = end_time - start_time
    print(f"Execution time: {elapsed_time:.4f} seconds")
