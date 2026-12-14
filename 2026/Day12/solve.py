import heapq
import re
import sys
import time
from collections import deque

input_file = "2026/Day12/input.txt"
top_room = "T"
expansions = 8

UP, RIGHT, DOWN, LEFT = 0, 1, 2, 3
sides = (UP, RIGHT, DOWN, LEFT)
moves = {UP: (-1, 0), RIGHT: (0, 1), DOWN: (1, 0), LEFT: (0, -1)}
INF = float("inf")

def opposite(side):
  return (side + 2) % 4

def parse(text):
  room_lines = {}
  name = None
  for line in text.splitlines():
    if header := re.match(r'^\s*Room "(.)":\s*$', line):
      name = header.group(1)
      room_lines[name] = []
    elif line.strip() and name is not None:
      room_lines[name].append(line.strip())

  # each block is a square recursive grid followed by a square mundane grid
  recursive, mundane = {}, {}
  for name, lines in room_lines.items():
    size = len(lines[0])
    recursive[name], mundane[name] = lines[:size], lines[size:]
  return recursive, mundane

def room_doors(grid):
  # walking distance between the doorways of one mundane room (INF if they don't connect)
  size = len(grid)
  middle = size // 2
  door_cells = {UP: (0, middle), DOWN: (size - 1, middle), LEFT: (middle, 0), RIGHT: (middle, size - 1)}

  # every doorway must sit in the middle of its wall, or rooms won't line up the way this solver assumes
  edges = {UP: grid[0], DOWN: grid[-1], LEFT: "".join(row[0] for row in grid), RIGHT: "".join(row[-1] for row in grid)}
  for side, edge in edges.items():
    if any(cell == "." for position, cell in enumerate(edge) if position != middle):
      raise ValueError("found a doorway that isn't in the middle of its wall")

  open_doors = {side: cell for side, cell in door_cells.items() if grid[cell[0]][cell[1]] == "."}
  distance = {(a, b): INF for a in sides for b in sides}
  for side, start in open_doors.items():
    seen = {start: 0}
    queue = deque([start])
    while queue:
      row, col = queue.popleft()
      for d_row, d_col in moves.values():
        nxt = (row + d_row, col + d_col)
        if 0 <= nxt[0] < size and 0 <= nxt[1] < size and grid[nxt[0]][nxt[1]] == "." and nxt not in seen:
          seen[nxt] = seen[(row, col)] + 1
          queue.append(nxt)
    for other, cell in open_doors.items():
      if cell in seen:
        distance[(side, other)] = seen[cell]

  return distance

def block_doors(layout, child_doors):
  # treat each child block as a room with four doorways and find the distances between
  # this block's own four middle doorways; the walk may wander through any of the children
  width = len(layout)
  middle = width // 2

  def neighbors(node):
    row, col, side = node
    inside = child_doors[layout[row][col]]
    for other in sides:
      if other != side and inside[(side, other)] < INF:
        yield (row, col, other), inside[(side, other)]
    d_row, d_col = moves[side]
    n_row, n_col = row + d_row, col + d_col
    if 0 <= n_row < width and 0 <= n_col < width:
      facing = opposite(side)
      if child_doors[layout[n_row][n_col]][(facing, facing)] == 0:
        yield (n_row, n_col, facing), 1

  def on_wall(row, col, side):
    return {UP: row == 0, DOWN: row == width - 1, LEFT: col == 0, RIGHT: col == width - 1}[side]

  # a doorway on this block's wall only matters if it links to another doorway on the wall;
  # the shortcut below is only valid if the middle ones are the only ones that do
  wall_ports = [(row, col, side) for row in range(width) for col in range(width) for side in sides
                if on_wall(row, col, side) and child_doors[layout[row][col]][(side, side)] == 0]
  component = {}
  for port in wall_ports:
    if port in component:
      continue
    group = {port}
    queue = deque([port])
    while queue:
      for nxt, _ in neighbors(queue.popleft()):
        if nxt not in group:
          group.add(nxt)
          queue.append(nxt)
    linked = [node for node in group if node in set(wall_ports)]
    for node in group:
      component[node] = linked
  for port in wall_ports:
    row, col, side = port
    along = col if side in (UP, DOWN) else row
    if along != middle and len(component[port]) > 1:
      raise ValueError("a block connects through a doorway that isn't in the middle of its wall")

  middles = {UP: (0, middle, UP), DOWN: (width - 1, middle, DOWN),
             LEFT: (middle, 0, LEFT), RIGHT: (middle, width - 1, RIGHT)}
  distance = {(a, b): INF for a in sides for b in sides}
  for side, start in middles.items():
    if child_doors[layout[start[0]][start[1]]][(side, side)] != 0:
      continue
    best = {start: 0}
    queue = [(0, start)]
    while queue:
      steps, node = heapq.heappop(queue)
      if steps > best[node]:
        continue
      for nxt, cost in neighbors(node):
        if steps + cost < best.get(nxt, INF):
          best[nxt] = steps + cost
          heapq.heappush(queue, (steps + cost, nxt))
    for other, port in middles.items():
      distance[(side, other)] = best.get(port, INF)

  return distance

def fewest_steps(recursive, mundane, expansion_count):
  # level 0 is a single mundane room; each level up is a grid of blocks from the level below
  doors = {name: room_doors(grid) for name, grid in mundane.items()}
  for _ in range(expansion_count + 1):
    doors = {name: block_doors(recursive[name], doors) for name in recursive}

  # starts are doorways in the leftmost column and ends in the rightmost; only the middle ones link up
  return doors[top_room][(LEFT, RIGHT)]

def part_one(recursive, mundane):
  return fewest_steps(recursive, mundane, expansions)

def part_two(recursive, mundane):
  return 0

def main():
  path = sys.argv[1] if len(sys.argv) > 1 else input_file

  with open(path, "r") as file:
    recursive, mundane = parse(file.read())

  answer_one = part_one(recursive, mundane)
  answer_two = part_two(recursive, mundane)

  print(f"Advent Of Code: Day 12 / Answer 1: Fewest steps across the workshop after {expansions} expansions: {answer_one}")
  print(f"Advent Of Code: Day 12 / Answer 2: {answer_two}")

if __name__ == "__main__":
    start_time = time.time()

    main()

    end_time = time.time()
    elapsed_time = end_time - start_time
    print(f"Execution time: {elapsed_time:.4f} seconds")
