"""
Part 1: Solved by AI (Claude)
1. Read the input file and parse lines into a list of junction boxes with (x, y, z) coordinates
2. Calculate the Euclidean distance between every pair of junction boxes
3. Sort all pairs by distance (shortest first)
4. Use Union-Find to connect the 1000 closest pairs:
    i. For each of the 1000 shortest pairs, union them into the same circuit
    ii. If already in the same circuit, nothing changes
5. Count the size of each circuit by finding each box's root
6. Multiply the sizes of the 3 largest circuits
7. Print the Part 1 result

Part 2: Solved by AI (Claude)
1. Using the same sorted list of all pairs by distance (shortest first)
2. Reinitialize Union-Find with all boxes in separate circuits
3. Iterate pairs in order, performing union only when two different circuits are merged
4. Track the last pair that actually merges two circuits
5. Stop when all boxes are in a single circuit
6. Multiply the X coordinates of the last two junction boxes merged
7. Print the Part 2 result
"""

import math
from collections import defaultdict
import time

def parse_input(filename):
    with open(filename, 'r') as f:
        lines = f.read().strip().split('\n')
    return [tuple(map(int, line.split(','))) for line in lines]

def get_all_pairs_sorted(boxes):
    """Get all pairs sorted by Euclidean distance."""
    pairs = []
    for i in range(len(boxes)):
        for j in range(i + 1, len(boxes)):
            dist = math.sqrt(sum((a - b)**2 for a, b in zip(boxes[i], boxes[j])))
            pairs.append((dist, i, j))
    pairs.sort()
    return pairs

class UnionFind:
    def __init__(self, n):
        self.parent = list(range(n))
        self.num_circuits = n  # track number of disjoint sets

    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, x, y):
        """Union two sets. Returns True if a merge happened, False if already connected."""
        rx, ry = self.find(x), self.find(y)
        if rx == ry:
            return False
        self.parent[rx] = ry
        self.num_circuits -= 1
        return True

def solve_part1(filename):
    boxes = parse_input(filename)
    pairs = get_all_pairs_sorted(boxes)

    uf = UnionFind(len(boxes))

    # Connect the 1000 closest pairs
    for i in range(min(1000, len(pairs))):
        _, box_i, box_j = pairs[i]
        # For Part 1, we apply union on the 1000 shortest pairs regardless of whether it merges
        uf.union(box_i, box_j)

    # Count circuit sizes
    sizes = defaultdict(int)
    for i in range(len(boxes)):
        sizes[uf.find(i)] += 1

    # Multiply three largest
    top_3 = sorted(sizes.values(), reverse=True)[:3]
    result = top_3[0] * top_3[1] * top_3[2]
    print(f"Part 1 Answer: {result}")
    return result

def solve_part2(filename):
    boxes = parse_input(filename)
    pairs = get_all_pairs_sorted(boxes)

    uf = UnionFind(len(boxes))
    last_connection = None

    for _, box_i, box_j in pairs:
        if uf.union(box_i, box_j):
            last_connection = (box_i, box_j)
            if uf.num_circuits == 1:
                break

    if last_connection is None:
        raise RuntimeError("No connection made; input may be invalid or empty.")

    b1 = boxes[last_connection[0]]
    b2 = boxes[last_connection[1]]
    result = b1[0] * b2[0]
    print(f"Part 2 Last connection: {b1} and {b2}")
    print(f"Part 2 Answer: {result}")
    return result

def main():
    filename = "2025/Day8/junction-box-positions.txt"
    solve_part1(filename)
    solve_part2(filename)

if __name__ == "__main__":
    start_time = time.time()

    main()

    end_time = time.time()
    elapsed_time = end_time - start_time
    print(f"Execution time: {elapsed_time:.4f} seconds")