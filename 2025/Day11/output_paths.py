import time
from functools import lru_cache

OUTPUT_NAME = 'out'

class Node:

    def __init__(self, name: str):
        self.name = name
        self.children = []


class Tree:
    def __init__(self, root_name: str, output_paths: dict):
        self.output_paths = output_paths
        self.root = self.create_tree(Node(root_name))

    def count_leaves_with_name(self, node: Node, name: str):
        if node.name == name:
            return 1

        count = 0
        for child in node.children:
            count += self.count_leaves_with_name(child, name)

        return count



    def create_tree(self, node: Node):
        node.children = [Node(child_name) for child_name in self.output_paths.get(node.name, [])]
        # print(f"created node {node.name} with children: {' '.join(child.name for child in node.children)}")
        for child in node.children:
            # print(f"\t created child node {child.name}")
            self.create_tree(child)

        return node


def read_output_paths():
    outputs = {}

    with open('2025/Day11/device-outputs.txt', 'r') as file:
        for line in file.readlines():
            node, children = line.split(':')
            outputs[node.strip()] = [child for child in children.strip().split()]

    # print(f"outputs: {outputs}")
    return outputs

# ---- Part 2 ----

def count_paths_via_nodes(graph: dict, start: str, target: str, must_visit_a: str, must_visit_b: str) -> int:
    """
    Count number of directed paths from start to target that visit both must_visit_a and must_visit_b (in any order).
    Uses DFS with memoization over (node, seen_a, seen_b).
    """
    @lru_cache(maxsize=None)
    def dfs(node: str, seen_a: bool, seen_b: bool) -> int:
        if node == target:
            return 1 if (seen_a and seen_b) else 0

        next_seen_a = seen_a or (node == must_visit_a)
        next_seen_b = seen_b or (node == must_visit_b)

        total = 0
        for child in graph.get(node, []):
            total += dfs(child, next_seen_a, next_seen_b)
        return total

    # Start state: have not yet "seen" the required nodes
    return dfs(start, False, False)

def main():
    output_paths = read_output_paths()

    # Part 1
    root_name = 'you'
    tree1 = Tree(root_name, output_paths)
    print(f"Number of paths from \'{root_name}\' to \'{OUTPUT_NAME}\': {tree1.count_leaves_with_name(tree1.root, OUTPUT_NAME)}")

    # Part 2
    start_name = 'svr'
    must_a = 'dac'
    must_b = 'fft'
    total_constrained = count_paths_via_nodes(output_paths, start_name, OUTPUT_NAME, must_a, must_b)
    print(f"Number of paths from '{start_name}' to '{OUTPUT_NAME}' that visit both '{must_a}' and '{must_b}': {total_constrained}")


if __name__ == "__main__":
    start_time = time.time()

    main()

    end_time = time.time()
    elapsed_time = end_time - start_time
    print(f"Execution time: {elapsed_time:.4f} seconds")