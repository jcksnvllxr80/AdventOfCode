import sys
import time
from collections import defaultdict, deque
from fractions import Fraction

input_file = "2026/Day6/input.txt"

# part two: where lights 1, 2 and 3 must go, and the light we want to find
anchors = {"1": (47, 30), "2": (29, 59), "3": (56, 35)}
wanted = "2026"

def build_graph(lines):
  graph = defaultdict(set)

  for line in lines:
    light, neighbors = line.split("-", 1)
    for neighbor in neighbors.split(","):
      # wires are undirected, so record both ends
      graph[light.strip()].add(neighbor.strip())
      graph[neighbor.strip()].add(light.strip())

  return graph

def distances_from(graph, start):
  distance = {start: 0}
  queue = deque([start])

  while queue:
    light = queue.popleft()
    for neighbor in graph[light]:
      if neighbor not in distance:
        distance[neighbor] = distance[light] + 1
        queue.append(neighbor)

  return distance

def middle_light(graph):
  # in a square grid only the corners have two wires, and walking distance is
  # manhattan distance, so the middle is the light closest to its furthest corner
  corners = [light for light, neighbors in graph.items() if len(neighbors) == 2]
  corner_distances = [distances_from(graph, corner) for corner in corners]

  return min(graph, key=lambda light: max(distance[light] for distance in corner_distances))

def part_one(lines):
  return middle_light(build_graph(lines))

def grid_positions(graph):
  # walking distance in a square grid is manhattan distance, so two corners on the same
  # side are enough to place every light: from corner (0,0) the distance is row + col,
  # and from corner (0, n-1) it is row + (n-1) - col
  corners = [light for light, neighbors in graph.items() if len(neighbors) == 2]
  first = distances_from(graph, corners[0])
  side = round(len(graph) ** 0.5) - 1
  second = distances_from(graph, next(corner for corner in corners[1:] if first[corner] == side))

  positions = {}
  for light in graph:
    row = (first[light] + second[light] - side) // 2
    positions[light] = (row, first[light] - row)
  return positions

# the eight ways to rotate or flip a grid
orientations = [lambda r, c: (r, c), lambda r, c: (-c, r), lambda r, c: (-r, -c), lambda r, c: (c, -r),
                lambda r, c: (r, -c), lambda r, c: (-c, -r), lambda r, c: (-r, c), lambda r, c: (c, r)]

def place(graph, anchors, light):
  positions = grid_positions(graph)
  (base, base_spot), *others = anchors.items()

  for turn in orientations:
    def offset(name):
      return turn(positions[name][0] - positions[base][0], positions[name][1] - positions[base][1])

    # the lights may be spaced further apart than 1, so allow any scale that fits every anchor
    scale = None
    fits = True
    for name, spot in others:
      for moved, target in zip(offset(name), (spot[0] - base_spot[0], spot[1] - base_spot[1])):
        if moved == 0:
          fits &= target == 0
        else:
          ratio = Fraction(target, moved)
          fits &= scale is None or ratio == scale
          scale = ratio
    if fits and scale is not None and scale > 0:
      x, y = offset(light)
      return tuple(base_spot[axis] + scale * value for axis, value in enumerate((x, y)))

  raise ValueError("no rotation or flip puts the anchor lights where they belong")

def part_two(lines, anchors=anchors, light=wanted):
  x, y = place(build_graph(lines), anchors, light)
  return f"{x},{y}"

def main():
  path = sys.argv[1] if len(sys.argv) > 1 else input_file

  with open(path, "r") as file:
    lines = [line.strip() for line in file.read().splitlines() if line.strip()]

  answer_one = part_one(lines)
  answer_two = part_two(lines)

  print(f"Advent Of Code: Day 6 / Answer 1: ID of the light in the middle of the grid: {answer_one}")
  print(f"Advent Of Code: Day 6 / Answer 2: Coordinates of light {wanted} once the grid is oriented: {answer_two}")

if __name__ == "__main__":
    start_time = time.time()

    main()

    end_time = time.time()
    elapsed_time = end_time - start_time
    print(f"Execution time: {elapsed_time:.4f} seconds")
