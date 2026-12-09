"""64-Maze Blitz: fastest Python shortest-path solver for grid mazes.

Contract (per the competition's RULES.txt, which is authoritative over the
listing's sample check): read the batch of mazes from /input/<id>.in and
write one line per maze to /output/<id>.out. Standard input/output are not
used in grading; a stdin/stdout fallback is kept only so the public sample
check can still be run locally when no /input file exists.

Input format: line 1 is T (1..64). Each maze starts with "R C" followed by
R lines of C characters: '.' open, '#' wall, 'S' start, 'E' exit.
Output: one line per maze, the fewest 4-directional steps from 'S' to 'E',
or -1 if unreachable.

Speed: BFS over a flat bytearray grid padded with walls (so no bounds
checks and no row wrap-around), distances kept in a plain int list used
as the visited set, level-by-level expansion over a list used as a queue.
"""

import os
import sys

HASH = 35  # ord('#')


def solve(data):
    lines = data.split(b"\n")
    pos = 0
    total = int(lines[pos])
    pos += 1
    answers = []
    for _ in range(total):
        parts = lines[pos].split(b" ")
        pos += 1
        rows = int(parts[0])
        cols = int(parts[1])
        width = cols + 2
        # Flat grid padded with walls on every side.
        grid = bytearray(b"#" * ((rows + 2) * width))
        for r in range(rows):
            row = lines[pos]
            pos += 1
            base = (r + 1) * width + 1
            grid[base:base + cols] = row
        start = grid.find(ord("S"))
        end = grid.find(ord("E"))
        dist = [-1] * ((rows + 2) * width)
        # List as a queue with a head index: faster than a deque here,
        # and level-by-level expansion keeps the step count without
        # storing a distance per cell (dist doubles as the visited set).
        queue = [start]
        head = 0
        dist[start] = 0
        steps = 0
        answer = -1
        while head < len(queue):
            steps += 1
            level_end = len(queue)
            while head < level_end:
                cell = queue[head]
                head += 1
                for nb in (cell - width, cell + width, cell - 1, cell + 1):
                    if grid[nb] != HASH and dist[nb] < 0:
                        if nb == end:
                            answer = steps
                            head = level_end = len(queue)
                            break
                        dist[nb] = steps
                        queue.append(nb)
                if answer >= 0:
                    break
            if answer >= 0:
                break
        answers.append(str(answer))
    return ("\n".join(answers) + "\n").encode()


def main():
    try:
        names = os.listdir("/input")
    except OSError:
        names = []
    if names:
        name = names[0]
        with open(os.path.join("/input", name), "rb") as f:
            data = f.read()
        out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
        os.makedirs("/output", exist_ok=True)
        with open(os.path.join("/output", out_name), "wb") as f:
            f.write(solve(data))
    else:
        sys.stdout.buffer.write(solve(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
