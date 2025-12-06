
"""
    1. read file and store lines in a list
    2. iterate through the list and append lines until a blank line in the fresh list
    3. after the blank_line, append lines to available_ingredients list
    4. iterate the fresh list and parse each item by splitting the string on "-" and creating a range from the first to 
    one greater than the second number, appending each number in that range to a fresh_ingredients set
    5. iterate through the available_ingredients list and check if each item is in the fresh_ingredients set
    6. count the number of available_fresh_ingredients that are in the set and print the number
"""
import time

input_file_path = "2025/Day5/ingredients-ranges-and-all-ingredients.txt"
available_ingredients = []


def parse_input_file():
    global fresh_ingredients, available_ingredients
    fresh_range_list = []

    with open(input_file_path) as file:
        found_blank_line = False
        for line in file.readlines():
            line = line.strip()
            if not found_blank_line:
                if line == "":
                    found_blank_line = True
                    continue

                (start, end) = line.split("-")
                fresh_range_list.append((start, end))
            else:
                available_ingredients.append(line)

    return fresh_range_list


def is_fresh_ingredient(fresh_ranges, ingredient):
    for (start, end) in fresh_ranges:
        if int(ingredient) >= int(start) and int(ingredient) <= int(end):
            return True

    return False


def get_fresh_available_ingredients(fresh_ranges) -> set:
    is_fresh_ingredient_list = set()
    for ingredient in available_ingredients:
        if is_fresh_ingredient(fresh_ranges, ingredient):
            is_fresh_ingredient_list.add(ingredient)
    
    return is_fresh_ingredient_list


def count_fresh_ingredient_ids(fresh_ranges) -> int:
    count = 0
    for (start, end) in fresh_ranges:
        count += (int(end) - int(start) + 1)
    
    return count


def sanitize_ranges(fresh_ranges) -> list:
    sanitized_ranges = []
    for (start, end) in fresh_ranges:
        sanitized_ranges.append((int(start), int(end)))
    
    sanitized_ranges.sort(key=lambda x: x[0])

    merged_ranges = []
    current_start, current_end = sanitized_ranges[0]

    for i in range(1, len(sanitized_ranges)):
        next_start, next_end = sanitized_ranges[i]
        if next_start <= current_end + 1:
            current_end = max(current_end, next_end)
        else:
            merged_ranges.append((current_start, current_end))
            current_start, current_end = next_start, next_end

    merged_ranges.append((current_start, current_end))
    return merged_ranges


def main():
    sanitized_fresh_ranges = sanitize_ranges(parse_input_file())
    print("Number of available fresh ingredients: ", len(get_fresh_available_ingredients(sanitized_fresh_ranges)))
    print("Number of fresh ingredient IDs: ", count_fresh_ingredient_ids(sanitized_fresh_ranges))


if __name__ == "__main__":
    start_time = time.time()

    main()

    end_time = time.time()
    elapsed_time = end_time - start_time
    print(f"Execution time: {elapsed_time:.4f} seconds")
