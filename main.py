#!/usr/bin/env python3
"""64-Maze Blitz entry: fastest shortest-path solver for a batch of mazes.

Reads the batch from /input/<id>.in (the only file in /input) and writes
one answer per maze to /output/<id>.out: the minimum number of
4-directional steps from 'S' to 'E', or -1 when 'E' is unreachable.

Method: each maze is flattened into one bytearray padded with a wall
border, so a step is index arithmetic with no bounds checks, and a
bidirectional breadth-first search expands the smaller frontier layer
by layer until the two searches meet.
"""
import os
from array import array

WALL = 35  # '#'


def solve_maze(grid, width, start, goal):
    """Shortest step count from start to goal on a wall-padded flat grid."""
    dist_a = array("i", [-1]) * len(grid)
    dist_b = array("i", [-1]) * len(grid)
    dist_a[start] = 0
    dist_b[goal] = 0
    front_a = [start]
    front_b = [goal]
    depth_a = 0
    depth_b = 0
    best = -1
    g = grid
    w = width
    while front_a and front_b:
        if len(front_a) <= len(front_b):
            depth_a += 1
            nxt = []
            push = nxt.append
            for u in front_a:
                for v in (u - 1, u + 1, u - w, u + w):
                    other = dist_b[v]
                    if other != -1:
                        total = depth_a + other
                        if best == -1 or total < best:
                            best = total
                    elif g[v] != WALL and dist_a[v] == -1:
                        dist_a[v] = depth_a
                        push(v)
            front_a = nxt
        else:
            depth_b += 1
            nxt = []
            push = nxt.append
            for u in front_b:
                for v in (u - 1, u + 1, u - w, u + w):
                    other = dist_a[v]
                    if other != -1:
                        total = depth_b + other
                        if best == -1 or total < best:
                            best = total
                    elif g[v] != WALL and dist_b[v] == -1:
                        dist_b[v] = depth_b
                        push(v)
            front_b = nxt
        if best != -1 and depth_a + depth_b + 1 >= best:
            break
    return best


def solve_batch(data):
    """Parse a whole batch file's bytes and return the list of answers."""
    tokens = data.split()
    pos = 0
    t = int(tokens[pos])
    pos += 1
    answers = []
    for _ in range(t):
        rows = int(tokens[pos])
        cols = int(tokens[pos + 1])
        pos += 2
        width = cols + 2
        border = b"#" * width
        parts = [border]
        for _ in range(rows):
            parts.append(b"#" + tokens[pos] + b"#")
            pos += 1
        parts.append(border)
        grid = bytearray(b"".join(parts))
        start = grid.find(b"S")
        goal = grid.find(b"E")
        answers.append(solve_maze(grid, width, start, goal))
    return answers


def main() -> None:
    names = os.listdir("/input")
    name = names[0]
    with open(os.path.join("/input", name), "rb") as f:
        data = f.read()
    answers = solve_batch(data)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    os.makedirs("/output", exist_ok=True)
    with open(os.path.join("/output", out_name), "w", encoding="ascii", newline="") as f:
        f.write("\n".join(map(str, answers)))
        f.write("\n")


if __name__ == "__main__":
    main()
