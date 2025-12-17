import re
import heapq
from collections import deque
import sympy as sp
from itertools import product

# ---------- PARSE ----------
def parse(lines):
    machines = []
    for line in lines:
        lights = re.search(r'\[(.*?)\]', line)
        buttons = re.findall(r'\((.*?)\)', line)
        jolts = re.search(r'\{(.*?)\}', line)

        light_vec = None
        if lights:
            light_vec = tuple(1 if c == '#' else 0 for c in lights.group(1))

        button_vecs = []
        for b in buttons:
            if b.strip():
                button_vecs.append(tuple(map(int, b.split(','))))
            else:
                button_vecs.append(tuple())

        jolt_vec = tuple(map(int, jolts.group(1).split(',')))

        machines.append((light_vec, button_vecs, jolt_vec))
    return machines


# ---------- PART 1 (MOD 2 BFS) ----------
def solve_part1(machines):
    total = 0

    for lights, buttons, _ in machines:
        n = len(lights)
        start = tuple([0] * n)
        target = lights

        q = deque([(start, 0)])
        seen = {start}

        while q:
            state, d = q.popleft()
            if state == target:
                total += d
                break

            for b in buttons:
                nxt = list(state)
                for i in b:
                    nxt[i] ^= 1
                nxt = tuple(nxt)

                if nxt not in seen:
                    seen.add(nxt)
                    q.append((nxt, d + 1))

    return total


# ---------- PART 2 (Recursive with Parity) ----------
def solve_part2(machines):
    def find_parity_patterns(buttons, n, parity_target):
        # Find all subsets of buttons (0 or 1 per button) that achieve the parity_target
        patterns = []
        m = len(buttons)
        for mask in range(1 << m):
            state = [0] * n
            presses = [0] * n
            for j in range(m):
                if mask & (1 << j):
                    for i in buttons[j]:
                        state[i] ^= 1
                        presses[i] += 1
            if tuple(state) == parity_target:
                patterns.append((mask, tuple(presses)))
        return patterns

    def min_presses(target, buttons, memo):
        target_tuple = tuple(target)
        if target_tuple in memo:
            return memo[target_tuple]
        if all(t == 0 for t in target):
            return 0
        if any(t < 0 for t in target):
            return 10**9

        n = len(target)
        parity_target = tuple(t % 2 for t in target)
        patterns = find_parity_patterns(buttons, n, parity_target)

        min_cost = 10**9
        for mask, presses in patterns:
            new_target = [(target[i] - presses[i]) // 2 for i in range(n)]
            cost = bin(mask).count('1') + 2 * min_presses(new_target, buttons, memo)
            min_cost = min(min_cost, cost)

        memo[target_tuple] = min_cost
        return min_cost

    total = 0
    for _, buttons, target in machines:
        memo = {}
        total += min_presses(target, buttons, memo)
    return total


# ---------- RUN ----------
if __name__ == "__main__":
    with open("2025/Day10/indicator-light-diagrams.txt") as f:
        lines = [l.strip() for l in f if l.strip()]

    machines = parse(lines)

    print("Part 1:", solve_part1(machines))  # should be 512
    print("Part 2:", solve_part2(machines))  # correct final answer
