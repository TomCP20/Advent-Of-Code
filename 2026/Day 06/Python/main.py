"""Advent of Code - 2026 - Day 6"""

from collections import defaultdict, deque


def bfs(graph: dict[int, set[int]], start: int):
    """Breadth-first search"""
    visited = {start}
    queue = deque([(start, 0)])
    max_distance = 0
    while queue:
        node, distance = queue.popleft()
        max_distance = max(distance, max_distance)
        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, distance + 1))
    return max_distance


def main():
    """Solves Part 1 and 2 of Day 6"""
    with open(0, encoding="utf-8") as f:
        lines = f.read().splitlines()
    graph: dict[int, set[int]] = defaultdict(set)
    for line in lines:
        head, tail = line.split("-")
        a = int(head)
        b = list(map(int, tail.split(",")))
        graph[a].update(b)
        for light in b:
            graph[light].add(a)
    eccentricity = {node: bfs(graph, node) for node in graph.keys()}
    print(min(eccentricity.items(), key=lambda x: x[1])[0])


main()
