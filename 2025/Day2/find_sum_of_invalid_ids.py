import time

def find_sum_of_invalid_ids_in_range_same_number_twice(start, end):
    print(f'Finding invalid IDs in range (twice): {start}-{end}')
    sum = 0
    for num in range(start, end + 1):
        num_as_str = str(num)
        if len(num_as_str) % 2 == 0:
            first_half = num_as_str[:len(num_as_str)//2]
            second_half = num_as_str[len(num_as_str)//2:]
            if first_half == second_half:
                print(f'Invalid ID found (twice): {num}')
                sum += num
    
    return sum


def find_sum_of_invalid_ids_in_range_same_number_any_amount(start, end):
    print(f'Finding invalid IDs in range (any amount): {start}-{end}')
    sum = 0
    for num in range(start, end + 1):
        num_as_str = str(num)
        if len(num_as_str) < 2:
            continue

        # find out if every character in the string is the same
        if len(set(num_as_str)) == 1:
            print(f'Invalid ID found (any amount) all characters are the same: {num}')
            sum += num
            continue

        for length in range(2, len(num_as_str) // 2 + 1):
            if len(num_as_str) % length == 0:
                list_of_possible_repeats = []
                for i in range(0, len(num_as_str) // length):
                    list_of_possible_repeats.append(num_as_str[i * length:(i + 1) * length])

                if len(set(list_of_possible_repeats)) == 1:
                    if len(num_as_str) == 10:
                        print(f'Invalid ID found (any amount) with {len(num_as_str) // length} repeats: {num}')
                    sum += num
                    break
    
    return sum


def main():
    ranges = []
    with open("2025/Day2/invalid-id-ranges.txt") as f:
        lines = f.readlines()
        for line in lines:
            ranges = line.split(",")
        print(f'list of ranges: {ranges}')
    
    sum_invalid_ids_twice = 0
    sum_invalid_ids_any = 0
    for range in ranges:
        r = range.strip().split("-")
        start = int(r[0])
        end = int(r[1])
        sum_invalid_ids_twice += find_sum_of_invalid_ids_in_range_same_number_twice(start, end)
        sum_invalid_ids_any += find_sum_of_invalid_ids_in_range_same_number_any_amount(start, end)
    
    print(f'Sum of invalid IDs with same number twice: {sum_invalid_ids_twice}')
    print(f'Sum of invalid IDs with same number any amount: {sum_invalid_ids_any}')


if __name__ == "__main__":
    start_time = time.time()

    main()

    end_time = time.time()
    elapsed_time = end_time - start_time
    print(f"Execution time: {elapsed_time:.4f} seconds")
