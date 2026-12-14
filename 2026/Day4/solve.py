import sys
import time

input_file = "2026/Day4/input.txt"
unknown = "?"

def min_instructions(barcode):
  # an instruction list of length p prints position i with instruction i % p,
  # so p works when every known color sharing the same i % p agrees
  for period in range(1, len(barcode) + 1):
    slots = {}
    if all(slots.setdefault(i % period, color) == color
           for i, color in enumerate(barcode) if color != unknown):
      return period
  return 1

def part_one(barcodes):
  return sum(min_instructions(barcode) for barcode in barcodes)

def part_two(barcodes):
  # the list was really one long barcode split across lines
  return min_instructions("".join(barcodes))

def main():
  path = sys.argv[1] if len(sys.argv) > 1 else input_file

  with open(path, "r") as file:
    barcodes = [line.strip() for line in file.read().splitlines() if line.strip()]

  answer_one = part_one(barcodes)
  answer_two = part_two(barcodes)

  print(f"Advent Of Code: Day 4 / Answer 1: Total instructions to reprint every barcode: {answer_one}")
  print(f"Advent Of Code: Day 4 / Answer 2: Instructions to reprint the single giant barcode: {answer_two}")

if __name__ == "__main__":
    start_time = time.time()

    main()

    end_time = time.time()
    elapsed_time = end_time - start_time
    print(f"Execution time: {elapsed_time:.4f} seconds")
