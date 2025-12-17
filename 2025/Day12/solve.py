import sys
from collections import defaultdict
import time

def parse_input():
    with open("2025/Day12/tree-input.txt", 'r') as f:
        lines = f.read().splitlines()
    
    shapes = []
    regions = []
    parsing_shapes = True
    current_shape = []
    
    for line in lines:
        line = line.strip()
        if not line:
            if parsing_shapes and current_shape:
                shapes.append(current_shape)
                current_shape = []
            continue
        if ':' in line and 'x' not in line:
            # start of shape
            if current_shape:
                shapes.append(current_shape)
            current_shape = []
        elif 'x' in line and ':' in line:
            # region
            parsing_shapes = False
            parts = line.split(':')
            wxh = parts[0].strip()
            w, h = map(int, wxh.split('x'))
            counts = list(map(int, parts[1].strip().split()))
            regions.append((w, h, counts))
        else:
            if parsing_shapes:
                current_shape.append(line)
    
    if current_shape:
        shapes.append(current_shape)
    
    return shapes, regions

def get_positions(grid):
    pos = set()
    for i in range(len(grid)):
        for j in range(len(grid[0])):
            if grid[i][j] == '#':
                pos.add((i, j))
    return pos

def rotate(pos, h, w):
    new_pos = set()
    for i, j in pos:
        new_pos.add((j, h - 1 - i))
    return new_pos

def flip_h(pos, h, w):
    new_pos = set()
    for i, j in pos:
        new_pos.add((i, w - 1 - j))
    return new_pos

def normalize(pos):
    if not pos:
        return pos
    min_i = min(i for i, j in pos)
    min_j = min(j for i, j in pos)
    return {(i - min_i, j - min_j) for i, j in pos}

def get_all_orientations(grid):
    h = len(grid)
    w = len(grid[0])
    pos = get_positions(grid)
    orientations = set()
    
    # original
    orientations.add(frozenset(normalize(pos)))
    
    # rotations
    current = pos
    for _ in range(3):
        current = rotate(current, h, w)
        orientations.add(frozenset(normalize(current)))
    
    # flip horizontal
    flipped = flip_h(pos, h, w)
    orientations.add(frozenset(normalize(flipped)))
    
    # rotations of flipped
    current = flipped
    for _ in range(3):
        current = rotate(current, h, w)
        orientations.add(frozenset(normalize(current)))
    
    return [set(ori) for ori in orientations]

def can_fit(w, h, counts, all_shapes, shape_sizes):
    total_cells_needed = sum(shape_sizes[idx] * cnt for idx, cnt in enumerate(counts))
    if total_cells_needed > w * h:
        return False
    
    shape_list = []
    for idx, cnt in enumerate(counts):
        shape_list.extend([idx] * cnt)
    
    # sort by size descending
    shape_list.sort(key=lambda idx: shape_sizes[idx], reverse=True)
    
    occupied = set()
    
    def backtrack(index):
        if index == len(shape_list):
            return True
        shape_idx = shape_list[index]
        for ori in all_shapes[shape_idx]:
            if not ori:
                continue
            max_di = max(di for di, dj in ori)
            max_dj = max(dj for di, dj in ori)
            for x in range(h - max_di):
                for y in range(w - max_dj):
                    can_place = True
                    for di, dj in ori:
                        if (x + di, y + dj) in occupied:
                            can_place = False
                            break
                    if can_place:
                        # place
                        for di, dj in ori:
                            occupied.add((x + di, y + dj))
                        if backtrack(index + 1):
                            return True
                        # remove
                        for di, dj in ori:
                            occupied.remove((x + di, y + dj))
        return False
    
    return backtrack(0)

def main():
    shapes, regions = parse_input()
    
    all_shapes = []
    shape_sizes = []
    for grid in shapes:
        oris = get_all_orientations(grid)
        all_shapes.append(oris)
        shape_sizes.append(len(oris[0]) if oris else 0)
    
    count = 0
    for w, h, counts in regions:
        if can_fit(w, h, counts, all_shapes, shape_sizes):
            count += 1
    
    print(count)

if __name__ == "__main__":
    start_time = time.time()

    main()

    end_time = time.time()
    elapsed_time = end_time - start_time
    print(f"Execution time: {elapsed_time:.4f} seconds")