import sys
import threading
import time

input_file = "2026/Day9/input.txt"
obstruction = "#"
damaged = "."

# which way each trace connects, and what it costs to print
UP, DOWN, LEFT, RIGHT = (-1, 0), (1, 0), (0, -1), (0, 1)
shapes = {
  "|": {UP, DOWN},
  "-": {LEFT, RIGHT},
  "F": {DOWN, RIGHT},
  "7": {DOWN, LEFT},
  "L": {UP, RIGHT},
  "J": {UP, LEFT},
}
base_cost = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}

def deduce(grid):
  rows, cols = len(grid), len(grid[0])
  # every trace keeps a set of shapes it could still be; an obstruction has no options
  options = {}
  for row, line in enumerate(grid):
    for col, cell in enumerate(line):
      if cell == damaged:
        options[(row, col)] = set(shapes)
      elif cell in shapes:
        options[(row, col)] = {cell}

  def could_connect(cell, direction):
    # what this cell might do toward direction: some subset of {True, False}
    return {direction in shapes[shape] for shape in options[cell]}

  changed = True
  while changed:
    changed = False
    for (row, col), possible in options.items():
      for direction in (UP, DOWN, LEFT, RIGHT):
        neighbor = (row + direction[0], col + direction[1])
        if neighbor in options:
          allowed = could_connect(neighbor, (-direction[0], -direction[1]))
        else:
          # the board edge and obstructions never connect back
          allowed = {False}
        keep = {shape for shape in possible if (direction in shapes[shape]) in allowed}
        if keep != possible:
          possible &= keep
          changed = True

  return {cell: next(iter(possible)) for cell, possible in options.items() if len(possible) == 1}

def print_time(grid):
  return sum(base_cost[shape] * (1 + row + 1000 * col) for (row, col), shape in deduce(grid).items())

def part_one(grid):
  return print_time(grid)

def repair_loop(grid):
  # decide every link between neighboring traces so each trace has exactly two links
  # and they all join into one closed loop
  cells = [(r, c) for r, line in enumerate(grid) for c, cell in enumerate(line) if cell != obstruction]
  index = {cell: i for i, cell in enumerate(cells)}
  total = len(cells)

  links = []                            # (cell a, cell b, direction from a to b)
  cell_links = [[] for _ in cells]      # (link id, direction from this cell)
  link_between = {}
  for (r, c), i in index.items():
    for d in (DOWN, RIGHT):
      j = index.get((r + d[0], c + d[1]))
      if j is not None:
        link = len(links)
        links.append((i, j))
        cell_links[i].append((link, d))
        cell_links[j].append((link, (-d[0], -d[1])))
        link_between[(i, j)] = link_between[(j, i)] = link

  state = [0] * len(links)              # 1 on, -1 off, 0 not decided yet
  on = [0] * total
  open_links = [len(found) for found in cell_links]
  end = list(range(total))              # for a path's endpoint: the other endpoint
  size = [1] * total                    # for a path's endpoint: how many cells the path covers
  trail = []                            # (list, position, old value) so guesses can be undone
  pending = []

  def change(values, position, value):
    trail.append((values, position, values[position]))
    values[position] = value

  def decide(link, value):
    if state[link]:
      return state[link] == value
    a, b = links[link]
    change(state, link, value)
    change(open_links, a, open_links[a] - 1)
    change(open_links, b, open_links[b] - 1)
    if value == 1:
      if on[a] == 2 or on[b] == 2:
        return False
      if end[a] == b:
        # this closes a loop, which is only allowed if the loop holds every trace
        if size[a] != total:
          return False
      else:
        end_a, end_b, joined = end[a], end[b], size[a] + size[b]
        change(end, end_a, end_b)
        change(end, end_b, end_a)
        change(size, end_a, joined)
        change(size, end_b, joined)
        pending.extend((end_a, end_b))
      change(on, a, on[a] + 1)
      change(on, b, on[b] + 1)
    pending.extend((a, b))
    return True

  def propagate():
    while pending:
      i = pending.pop()
      if on[i] + open_links[i] < 2:
        return False
      undecided = [link for link, _ in cell_links[i] if not state[link]]
      if on[i] == 2:
        if not all(decide(link, -1) for link in undecided):
          return False
      elif on[i] + len(undecided) == 2:
        if not all(decide(link, 1) for link in undecided):
          return False
      elif on[i] == 1 and size[i] != total:
        # joining the two ends of the same path early would close a small loop
        link = link_between.get((i, end[i]))
        if link is not None and not state[link] and not decide(link, -1):
          return False
    return True

  def undo(mark):
    del pending[:]
    while len(trail) > mark:
      values, position, old = trail.pop()
      values[position] = old

  def search():
    choices = [i for i in range(total) if open_links[i] and on[i] < 2]
    if not choices:
      return all(count == 2 for count in on)
    # guess where the fewest options are left
    cell = min(choices, key=lambda i: (on[i] != 1, open_links[i]))
    link = next(link for link, _ in cell_links[cell] if not state[link])
    for value in (1, -1):
      mark = len(trail)
      if decide(link, value) and propagate() and search():
        return True
      undo(mark)
    return False

  for (r, c), i in index.items():
    shape = grid[r][c]
    if shape in shapes:
      if any(d not in {direction for _, direction in cell_links[i]} for d in shapes[shape]):
        raise ValueError(f"trace at {r},{c} points off the board or into an obstruction")
      for link, d in cell_links[i]:
        if not decide(link, 1 if d in shapes[shape] else -1):
          raise ValueError("the undamaged traces can't all be part of one loop")
  pending.extend(range(total))
  if not (propagate() and search()):
    raise ValueError("there is no way to repair the board into a single loop")

  by_directions = {frozenset(directions): shape for shape, directions in shapes.items()}
  return {cells[i]: by_directions[frozenset(d for link, d in cell_links[i] if state[link] == 1)] for i in range(total)}

def part_two(grid):
  return sum(base_cost[shape] * (1 + row + 1000 * col) for (row, col), shape in repair_loop(grid).items())

def main():
  sys.setrecursionlimit(1000000)
  path = sys.argv[1] if len(sys.argv) > 1 else input_file

  with open(path, "r") as file:
    grid = [line.strip() for line in file.read().splitlines() if line.strip()]

  answer_one = part_one(grid)
  answer_two = part_two(grid)

  print(f"Advent Of Code: Day 9 / Answer 1: Microseconds to print the circuit board: {answer_one}")
  print(f"Advent Of Code: Day 9 / Answer 2: Microseconds to print the fully repaired loop: {answer_two}")

if __name__ == "__main__":
    start_time = time.time()

    # the repair search can guess deeply, so give it a big stack
    threading.stack_size(64 * 1024 * 1024)
    worker = threading.Thread(target=main)
    worker.start()
    worker.join()

    end_time = time.time()
    elapsed_time = end_time - start_time
    print(f"Execution time: {elapsed_time:.4f} seconds")
