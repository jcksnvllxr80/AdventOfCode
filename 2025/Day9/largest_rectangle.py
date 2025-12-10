

from typing import List, Tuple
from pathlib import Path
import time

Point = Tuple[int, int]
Edge = Tuple[Point, Point]


def read_coordinates() -> List[Point]:
    # Allow running from repo root or from this file's directory
    possible_paths = [
        Path("2025/Day9/red-tile-coords.txt"),
        Path(__file__).with_name("red-tile-coords.txt"),
    ]
    for p in possible_paths:
        if p.exists():
            with open(p, "r") as file:
                lines = file.readlines()
            coords: List[Point] = []
            for line in lines:
                line = line.strip()
                if not line:
                    continue
                xs, ys = line.split(",")
                coords.append((int(xs), int(ys)))
            return coords
    raise FileNotFoundError("red-tile-coords.txt not found in expected locations")


def rect_area_inclusive(a: Point, b: Point) -> int:
    return (abs(a[0] - b[0]) + 1) * (abs(a[1] - b[1]) + 1)


def part1_max_area(coords: List[Point]) -> Tuple[int, Tuple[int, int]]:
    max_area = 0
    max_pair = (0, 0)
    for i, p1 in enumerate(coords):
        for j, p2 in enumerate(coords[i + 1 :], start=i + 1):
            area = rect_area_inclusive(p1, p2)
            if area > max_area:
                max_area = area
                max_pair = (i, j)
    return max_area, max_pair


def build_polygon_edges(coords: List[Point]) -> List[Edge]:
    edges: List[Edge] = []
    n = len(coords)
    for i in range(n):
        a = coords[i]
        b = coords[(i + 1) % n]
        # Expect axis-aligned segments per problem
        if not (a[0] == b[0] or a[1] == b[1]):
            # If this happens, input violates the stated rule
            raise ValueError(f"Non axis-aligned consecutive points: {a} -> {b}")
        edges.append((a, b))
    return edges


def point_on_segment(px: float, py: float, a: Point, b: Point) -> bool:
    # Axis-aligned only
    (x1, y1), (x2, y2) = a, b
    if x1 == x2:  # vertical
        if abs(px - x1) > 1e-9:
            return False
        return min(y1, y2) - 1e-9 <= py <= max(y1, y2) + 1e-9
    else:  # horizontal
        if abs(py - y1) > 1e-9:
            return False
        return min(x1, x2) - 1e-9 <= px <= max(x1, x2) + 1e-9


def point_in_polygon_inclusive(px: float, py: float, edges: List[Edge]) -> bool:
    # Even-odd rule ray casting to the right; boundary inclusive
    # Check boundary first
    for a, b in edges:
        if point_on_segment(px, py, a, b):
            return True
    inside = False
    for (x1, y1), (x2, y2) in edges:
        # Only consider edges that cross the horizontal ray at y=py
        if y1 == y2:  # horizontal edge
            continue
        # Ensure y1 < y2
        if y1 > y2:
            x1, x2 = x2, x1
            y1, y2 = y2, y1
        if py <= y1 or py > y2:
            continue
        # Compute x coordinate of intersection
        # Edge is vertical for orthogonal polygon
        x_int = x1
        if x_int > px:
            inside = not inside
    return inside


def segments_improper_intersection(e1: Edge, e2: Edge) -> bool:
    # Return True if edges cross in a way that would indicate rectangle leaves the polygon.
    # We allow colinear overlaps and endpoint touching.
    (a1, a2), (b1, b2) = e1, e2
    # Determine orientation (axis aligned)
    def is_vertical(p, q):
        return p[0] == q[0]

    av = is_vertical(a1, a2)
    bv = is_vertical(b1, b2)

    # Colinear
    if av == bv:
        if av:  # both vertical
            if a1[0] != b1[0]:
                return False
            # Overlap in y?
            y1_min, y1_max = sorted([a1[1], a2[1]])
            y2_min, y2_max = sorted([b1[1], b2[1]])
            overlap_min = max(y1_min, y2_min)
            overlap_max = min(y1_max, y2_max)
            # Overlap or just touching is allowed
            return False  # colinear is always allowed
        else:  # both horizontal
            if a1[1] != b1[1]:
                return False
            # Overlap in x?
            x1_min, x1_max = sorted([a1[0], a2[0]])
            x2_min, x2_max = sorted([b1[0], b2[0]])
            overlap_min = max(x1_min, x2_min)
            overlap_max = min(x1_max, x2_max)
            return False  # colinear is always allowed

    # One vertical, one horizontal
    if av and not bv:
        vx = a1[0]
        hy = b1[1]
        ax_min, ax_max = vx, vx
        ay_min, ay_max = sorted([a1[1], a2[1]])
        bx_min, bx_max = sorted([b1[0], b2[0]])
        by_min, by_max = hy, hy
    elif not av and bv:
        vx = b1[0]
        hy = a1[1]
        ax_min, ax_max = b1[0], b1[0]
        ay_min, ay_max = sorted([b1[1], b2[1]])
        bx_min, bx_max = sorted([a1[0], a2[0]])
        by_min, by_max = a1[1], a1[1]
    else:
        # Should not reach here
        return False

    # Check if the segments cross at a single interior point
    crosses = (bx_min <= vx <= bx_max) and (ay_min <= hy <= ay_max)
    if not crosses:
        return False
    # If they only touch at endpoints, allow
    # Determine the intersection point
    ix, iy = vx, hy
    if ix in {a1[0], a2[0]} and iy in {a1[1], a2[1]}:
        return False
    if ix in {b1[0], b2[0]} and iy in {b1[1], b2[1]}:
        return False
    return True


def rect_edges(a: Point, b: Point) -> List[Edge]:
    x1, x2 = sorted([a[0], b[0]])
    y1, y2 = sorted([a[1], b[1]])
    p1 = (x1, y1)
    p2 = (x2, y1)
    p3 = (x2, y2)
    p4 = (x1, y2)
    # If width or height is zero, edges will have overlapping segments, which is okay
    return [(p1, p2), (p2, p3), (p3, p4), (p4, p1)]


def rect_center(a: Point, b: Point) -> Tuple[float, float]:
    return ((a[0] + b[0]) / 2.0, (a[1] + b[1]) / 2.0)


def part2_max_area(coords: List[Point]) -> Tuple[int, Tuple[int, int]]:
    edges = build_polygon_edges(coords)
    max_area = 0
    max_pair = (0, 0)
    # Optional: bounding box quick reject
    xs = [x for x, _ in coords]
    ys = [y for _, y in coords]
    min_x, max_x = min(xs), max(xs)
    min_y, max_y = min(ys), max(ys)

    for i, a in enumerate(coords):
        for j, b in enumerate(coords[i + 1 :], start=i + 1):
            # Quick bounding box containment
            x1, x2 = sorted([a[0], b[0]])
            y1, y2 = sorted([a[1], b[1]])
            if x1 < min_x or x2 > max_x or y1 < min_y or y2 > max_y:
                continue

            # Quick inclusion test: center and four corners must be inside/on boundary
            cx, cy = rect_center(a, b)
            if not point_in_polygon_inclusive(cx, cy, edges):
                continue
            corners = [(x1, y1), (x1, y2), (x2, y1), (x2, y2)]
            all_inside = True
            for (qx, qy) in corners:
                if not point_in_polygon_inclusive(qx, qy, edges):
                    all_inside = False
                    break
            if not all_inside:
                continue

            # Check for improper intersections between rect edges and polygon edges
            r_edges = rect_edges(a, b)
            invalid = False
            for re in r_edges:
                # Early break if any improper intersection found
                for pe in edges:
                    if segments_improper_intersection(re, pe):
                        invalid = True
                        break
                if invalid:
                    break
            if invalid:
                continue

            area = rect_area_inclusive(a, b)
            if area > max_area:
                max_area = area
                max_pair = (i, j)

    return max_area, max_pair


def main():
    coordinates = read_coordinates()

    # Part 1
    p1_area, (i1, j1) = part1_max_area(coordinates)
    print(
        f"Part 1 — Largest rectangle area: {p1_area} using corners {coordinates[i1]} and {coordinates[j1]}"
    )

    # Part 2
    p2_area, (i2, j2) = part2_max_area(coordinates)
    print(
        f"Part 2 — Largest rectangle area (red+green only): {p2_area} using corners {coordinates[i2]} and {coordinates[j2]}"
    )



if __name__ == "__main__":
    start_time = time.time()

    main()

    end_time = time.time()
    elapsed_time = end_time - start_time
    print(f"Execution time: {elapsed_time:.4f} seconds")