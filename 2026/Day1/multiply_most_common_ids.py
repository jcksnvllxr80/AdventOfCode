import re
import sys
import time
from collections import Counter

input_file = "2026/Day1/shed-ids.txt"
search_pattern = r'\d+'  # every integer ID in the file (handles one-per-line or comma separated)

def main():
  path = sys.argv[1] if len(sys.argv) > 1 else input_file

  with open(path, "r") as file:
    ids = [int(match) for match in re.findall(search_pattern, file.read())]

  id_counts = Counter(ids)
  most_common = id_counts.most_common(3)
  # print(f"Most common IDs (id, count): {most_common}")

  product = 1
  for id_value, _count in most_common:
    product *= id_value

  least_common = id_counts.most_common()[:-4:-1]
  # print(f"Least common IDs (id, count): {least_common}")

  least_common_product = 1
  for id_value, _count in least_common:
    least_common_product *= id_value

  print(f"Advent Of Code: Day 1 / Answer 1: Product of the three most common IDs: {product}")
  print(f"Advent Of Code: Day 1 / Answer 2: Product of the three least common IDs: {least_common_product}")

if __name__ == "__main__":
    start_time = time.time()

    main()

    end_time = time.time()
    elapsed_time = end_time - start_time
    print(f"Execution time: {elapsed_time:.4f} seconds")
