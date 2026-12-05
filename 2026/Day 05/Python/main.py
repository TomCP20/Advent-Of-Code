"""Advent of Code - 2026 - Day 5"""

from typing import Callable
from collections import deque


def get_function(button: str) -> Callable[[int], int]:
    """converts a button into a function"""
    match button[1:-1]:
        case "oct":
            return lambda x: int(oct(x)[2:])
        case "bksp":
            return lambda x: x // 10
        case s if s[0] == "*":
            return lambda x: x * int(s[1:])
        case s if s[0] == "/":
            return lambda x: x // int(s[1:])
        case s if "->" in s:
            a, b = s.split("->")
            return lambda x: int(str(x).replace(a, b))
        case s:
            return lambda x: x * 10 + int(s)


def bfs(functions: set[Callable[[int], int]], max_depth: int = -1):
    """Breadth-First Search"""
    visited = {0}
    queue = deque([(0, 0)])
    while queue:
        node, depth = queue.popleft()
        if depth == max_depth:
            continue
        for neighbor in (func(node) for func in functions):
            if neighbor < 10000 and neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, depth + 1))
    return visited

def main():
    """Solves Part 1 and 2 of Day 5"""
    with open(0, encoding="utf-8") as f:
        functions = set(map(get_function, f.read().split()))
    print(sum(bfs(functions, 3)))
    print(sum(bfs(functions)))


main()
