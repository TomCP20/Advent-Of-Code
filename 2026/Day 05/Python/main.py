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


def bfs_1(functions: list[Callable[[int], int]]):
    """Breadth-First Search"""
    visited = {0}
    queue = deque([(0, 0)])
    while queue:
        node, depth = queue.popleft()
        if depth == 3:
            continue
        for func in functions:
            neighbor = func(node)
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, depth + 1))
    return visited

def bfs_2(functions: list[Callable[[int], int]]):
    """Breadth-First Search"""
    visited = {0}
    queue = deque([0])
    while queue:
        node = queue.popleft()
        for func in functions:
            neighbor = func(node)
            if neighbor < 10000 and neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
    return visited


def main():
    """Solves Part 1 and 2 of Day 5"""
    with open(0, encoding="utf-8") as f:
        buttons = f.read().split()
    functions = list(map(get_function, buttons))
    print(sum(bfs_1(functions)))
    print(sum(bfs_2(functions)))


main()
