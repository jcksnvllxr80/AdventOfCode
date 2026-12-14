import heapq
import sys
import time
from collections import deque

input_file = "2026/Day10/input.txt"
crystal, robot, shelter = "#", "@", "S"
directions = ((-1, 0), (1, 0), (0, -1), (0, 1))

def open_cells(region):
  return {(row, col) for row, line in enumerate(region) for col, cell in enumerate(line) if cell != crystal}

def distances_from(cells, start):
  distance = {start: 0}
  queue = deque([start])

  while queue:
    row, col = queue.popleft()
    for d_row, d_col in directions:
      step = (row + d_row, col + d_col)
      if step in cells and step not in distance:
        distance[step] = distance[(row, col)] + 1
        queue.append(step)

  return distance

def matching_cost(robots, shelter_distances):
  # cheapest way to send each robot to its own shelter, ignoring the other robots;
  # one step changes this by at most 1, so it never overestimates what is left
  best = {0: 0}
  for position in robots:
    next_best = {}
    for used, cost in best.items():
      for index, distance in enumerate(shelter_distances):
        if not used & (1 << index) and position in distance:
          key = used | (1 << index)
          total = cost + distance[position]
          if total < next_best.get(key, float("inf")):
            next_best[key] = total
    best = next_best

  return min(best.values()) if best else float("inf")

def fewest_instructions(region):
  cells = open_cells(region)
  robots = tuple(sorted((r, c) for r, line in enumerate(region) for c, cell in enumerate(line) if cell == robot))
  shelters = [(r, c) for r, line in enumerate(region) for c, cell in enumerate(line) if cell == shelter]
  shelter_distances = [distances_from(cells, spot) for spot in shelters]

  # A* over where all the robots are; robots are interchangeable, so positions are kept sorted.
  # Ties go to the state with more moves made, which heads straight for the goal when nobody blocks.
  goal = tuple(sorted(shelters))
  heuristic = {robots: matching_cost(robots, shelter_distances)}
  queue = [(heuristic[robots], 0, robots)]
  moves = {robots: 0}

  while queue:
    _, negative_moves, state = heapq.heappop(queue)
    made = -negative_moves
    if state == goal:
      return made
    if made > moves[state]:
      continue

    occupied = set(state)
    for index, (row, col) in enumerate(state):
      for d_row, d_col in directions:
        step = (row + d_row, col + d_col)
        if step not in cells or step in occupied:
          continue
        following = tuple(sorted(state[:index] + (step,) + state[index + 1:]))
        if made + 1 < moves.get(following, float("inf")):
          moves[following] = made + 1
          if following not in heuristic:
            heuristic[following] = matching_cost(following, shelter_distances)
          heapq.heappush(queue, (made + 1 + heuristic[following], -(made + 1), following))

  raise ValueError("the robots can't all reach a shelter")

def part_one(regions):
  product = 1
  for region in regions:
    product *= fewest_instructions(region)
  return product

def broadcast(state, direction, cells):
  # every robot tries the same move; the robot furthest along goes first, so a robot
  # can step into a tile that the robot ahead of it is leaving at the same time
  d_row, d_col = direction
  occupied = set(state)
  moved = []
  for row, col in sorted(state, key=lambda spot: -(spot[0] * d_row + spot[1] * d_col)):
    step = (row + d_row, col + d_col)
    if step in cells and step not in occupied:
      occupied.discard((row, col))
      occupied.add(step)
      moved.append(step)
    else:
      moved.append((row, col))
  return tuple(sorted(moved))

def fewest_broadcasts(region):
  cells = open_cells(region)
  robots = tuple(sorted((r, c) for r, line in enumerate(region) for c, cell in enumerate(line) if cell == robot))
  shelters = [(r, c) for r, line in enumerate(region) for c, cell in enumerate(line) if cell == shelter]
  goal = tuple(sorted(shelters))

  # one broadcast moves each robot at most one tile, so the robot furthest from any
  # shelter sets a lower bound on what is left
  nearest = {}
  for spot in shelters:
    for cell, distance in distances_from(cells, spot).items():
      nearest[cell] = min(distance, nearest.get(cell, distance))

  def estimate(state):
    return max(nearest.get(spot, float("inf")) for spot in state)

  queue = [(estimate(robots), 0, robots)]
  moves = {robots: 0}
  while queue:
    _, negative_moves, state = heapq.heappop(queue)
    made = -negative_moves
    if state == goal:
      return made
    if made > moves[state]:
      continue
    for direction in directions:
      following = broadcast(state, direction, cells)
      if following != state and made + 1 < moves.get(following, float("inf")):
        moves[following] = made + 1
        heapq.heappush(queue, (made + 1 + estimate(following), -(made + 1), following))

  raise ValueError("no broadcast sequence gets every robot into a shelter")

def part_two(regions):
  product = 1
  for region in regions:
    product *= fewest_broadcasts(region)
  return product

def main():
  path = sys.argv[1] if len(sys.argv) > 1 else input_file

  with open(path, "r") as file:
    regions = [block.splitlines() for block in file.read().strip().split("\n\n")]

  answer_one = part_one(regions)
  answer_two = part_two(regions)

  print(f"Advent Of Code: Day 10 / Answer 1: Product of the fewest instructions for each region: {answer_one}")
  print(f"Advent Of Code: Day 10 / Answer 2: Product of the fewest broadcast instructions for each region: {answer_two}")

if __name__ == "__main__":
    start_time = time.time()

    main()

    end_time = time.time()
    elapsed_time = end_time - start_time
    print(f"Execution time: {elapsed_time:.4f} seconds")
