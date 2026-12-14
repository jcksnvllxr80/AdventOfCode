import re
import sys
import time
from fractions import Fraction

input_file = "2026/Day7/input.txt"
target = "SHOVEL"
buried = "X"  # part two: the barrel is buried under the location named X

absolute = re.compile(r"^(\w+) is at (-?\d+),\s*(-?\d+)$")
relative = re.compile(r"^(\w+) is ([+-]?\d+),\s*([+-]?\d+) from (\w+)$")
midpoint = re.compile(r"^(\w+) is between (\w+) and (\w+)$")

def parse(lines):
  # every line is a fact about one or more locations; a name can appear in several of them
  facts = []
  for line in lines:
    if match := absolute.match(line):
      name, x, y = match.groups()
      facts.append(("at", name, (Fraction(int(x)), Fraction(int(y)))))
    elif match := relative.match(line):
      name, dx, dy, origin = match.groups()
      facts.append(("from", name, origin, (int(dx), int(dy))))
    elif match := midpoint.match(line):
      name, first, second = match.groups()
      facts.append(("between", name, first, second))
    else:
      raise ValueError(f"unrecognized instruction: {line}")
  return facts

def equations(facts):
  # each fact becomes "sum of coefficient * location = constant", for x and y at once
  for fact in facts:
    if fact[0] == "at":
      yield {fact[1]: Fraction(1)}, fact[2]
    elif fact[0] == "from":
      _, name, origin, (dx, dy) = fact
      yield ({name: Fraction(1), origin: Fraction(-1)} if name != origin else {}), (Fraction(dx), Fraction(dy))
    else:
      _, name, first, second = fact
      coefficients = {}
      for location, weight in ((name, 2), (first, -1), (second, -1)):
        coefficients[location] = coefficients.get(location, 0) + Fraction(weight)
      yield {k: v for k, v in coefficients.items() if v}, (Fraction(0), Fraction(0))

def locate_all(facts):
  # exact gaussian elimination: chains of "between" facts can tie several unknown
  # locations together, so solving one fact at a time isn't always enough
  pivots = {}  # location -> (coefficients, constant), each reduced against every other pivot

  for coefficients, constant in equations(facts):
    coefficients = dict(coefficients)
    for name in [name for name in coefficients if name in pivots]:
      factor = coefficients.pop(name)
      other, other_constant = pivots[name]
      for key, value in other.items():
        if key != name:
          coefficients[key] = coefficients.get(key, 0) - factor * value
          if coefficients[key] == 0:
            del coefficients[key]
      constant = (constant[0] - factor * other_constant[0], constant[1] - factor * other_constant[1])

    if not coefficients:
      if constant != (0, 0):
        raise ValueError("the location instructions contradict each other")
      continue

    name = next(iter(coefficients))
    scale = coefficients[name]
    coefficients = {key: value / scale for key, value in coefficients.items()}
    constant = (constant[0] / scale, constant[1] / scale)

    # remove the new pivot from every earlier row
    for other_name, (other, other_constant) in pivots.items():
      if name in other:
        factor = other.pop(name)
        for key, value in coefficients.items():
          if key != name:
            other[key] = other.get(key, 0) - factor * value
            if other[key] == 0:
              del other[key]
        pivots[other_name] = (other, (other_constant[0] - factor * constant[0], other_constant[1] - factor * constant[1]))
    pivots[name] = (coefficients, constant)

  # a location is pinned down when its row mentions no other location
  return {name: constant for name, (coefficients, constant) in pivots.items() if len(coefficients) == 1}

def show(position):
  return ",".join(str(value.numerator) if value.denominator == 1 else str(float(value)) for value in position)

def part_one(known):
  return show(known[target])

def part_two(known):
  return show(known[buried])

def main():
  path = sys.argv[1] if len(sys.argv) > 1 else input_file

  with open(path, "r") as file:
    lines = [line.strip() for line in file.read().splitlines() if line.strip()]

  known = locate_all(parse(lines))
  answer_one = part_one(known)
  answer_two = part_two(known) if buried in known else "not enough information to place X"

  print(f"Advent Of Code: Day 7 / Answer 1: Location of the {target}: {answer_one}")
  print(f"Advent Of Code: Day 7 / Answer 2: Location of the {buried}: {answer_two}")

if __name__ == "__main__":
    start_time = time.time()

    main()

    end_time = time.time()
    elapsed_time = end_time - start_time
    print(f"Execution time: {elapsed_time:.4f} seconds")
