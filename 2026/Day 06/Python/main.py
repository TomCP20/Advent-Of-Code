"""Advent of Code - 2026 - Day 6"""

from collections import defaultdict, deque


def bfs(graph: dict[int, set[int]], start: int):
    """Calculate the Manhattan distance from start to every other node using Breadth-first search"""
    distances = {start: 0}
    queue = deque([start])
    while queue:
        node = queue.popleft()
        for neighbor in graph[node]:
            if neighbor not in distances:
                distances[neighbor] = distances[node] + 1
                queue.append(neighbor)
    return distances


def trilateration(
    coords: dict[int, tuple[tuple[int, int], dict[int, int]]],
    goal: int = 2026,
):
    """try to find goal using manhattan distance"""
    intersection: set[tuple[int, int]] = set()
    for (x, y), distances in coords.values():
        d = distances[goal]
        edge_points: set[tuple[int, int]] = set()
        for dx in range(d + 1):
            dy = d - dx
            edge_points |= {
                (x + dx, y + dy),
                (x + dx, y - dy),
                (x - dx, y + dy),
                (x - dx, y - dy),
            }
        if not intersection:
            intersection = edge_points
        else:
            intersection &= edge_points

    if len(intersection) == 1:
        return intersection.pop()
    return None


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
    eccentricity_map = {node: max(bfs(graph, node).values()) for node in graph.keys()}
    print(min(eccentricity_map.items(), key=lambda x: x[1])[0])

    coords = {
        1: ((47, 30), bfs(graph, 1)),
        2: ((29, 59), bfs(graph, 2)),
        3: ((56, 35), bfs(graph, 3)),
    }

    for node in graph.keys():
        if node in coords:
            continue
        point = trilateration(coords, node)
        if not point:
            continue
        coords[node] = (point, bfs(graph, node))
        result = trilateration(coords)
        if result:
            print(f"{result[0]},{result[1]}")
            return


main()
