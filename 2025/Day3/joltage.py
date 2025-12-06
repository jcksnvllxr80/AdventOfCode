"""
    1. read file into an array of lines
    2. for each line add the found largest concatenated digits to a sum
    3. call a function to handle the logic to find the largest concatenated digits and return the result
        a. find the max single digit from first to second-to-last character
        b. with the max single digit find the first occurrence of that digit in the line
        c. start from one more than the position of that occurrence to the end of the line finding the max
        d. concatenate the two max digits found and print and return the result from a function
    4. print the final sum
"""
import time

def find_largest_two_concatenated_digits(line: str) -> int:
    first_max = max(line[:-1])
    first_max_index = line.index(first_max)
    second_max = max(line[first_max_index + 1:])
    found_int = int(first_max + second_max)
    print(f"Largest two-digit concatenation in line '{line}': {found_int} @ indices {first_max_index}, {line.index(second_max, first_max_index + 1)}")
    return found_int


def find_largest_twelve_concatenated_digits(line: str) -> int:
    max_list = []
    start_pos = 0
    for i in list(range(11, -1, -1)):
        if i == 0:
            num_str = max(line[start_pos:])
            print(f"found max={num_str}; for line[{start_pos}:] '{line[start_pos:]}'")
        else:
            num_str = max(line[start_pos:-i])
            print(f"found max={num_str}; for line[{start_pos}:{-i}] '{line[start_pos:-i]}'")
        max_list.append(num_str)
        start_pos = line.index(num_str, start_pos) + 1

    found_int = int(''.join(max_list))
    print(f"Largest twelve-digit concatenation in line '{line}': {found_int}")
    return found_int


def main():
    largest_two_digit_concatenation_sum = 0
    largest_twelve_digit_concatenation_sum = 0

    lines = []
    with open("2025/Day3/battery-banks.txt", "r") as file:
        lines = file.readlines()

    for line in lines:
        line = line.strip()
        
        if len(line) < 2:
            continue
        largest_two_digit_concatenation_sum += find_largest_two_concatenated_digits(line)

        if len(line) < 12:
            continue
        largest_twelve_digit_concatenation_sum += find_largest_twelve_concatenated_digits(line)

    print("Sum of largest two-digit concatenations:", largest_two_digit_concatenation_sum)
    print("Sum of largest twelve-digit concatenations:", largest_twelve_digit_concatenation_sum)


if __name__ == "__main__":
    start_time = time.time()

    main()

    end_time = time.time()
    elapsed_time = end_time - start_time
    print(f"Execution time: {elapsed_time:.4f} seconds")
