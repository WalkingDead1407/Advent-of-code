import sys
from collections import deque


def solve_region(grid):
    cells = [(r, c) for r, row in enumerate(grid) for c, ch in enumerate(row) if ch != "#"]
    index = {cell: i for i, cell in enumerate(cells)}
    moves = [[index.get((r + dr, c + dc), -1) for r, c in cells] for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1))]
    start = tuple(i for i, (r, c) in enumerate(cells) if grid[r][c] == "@")
    shelters = [i for i, (r, c) in enumerate(cells) if grid[r][c] == "S"]
    if not start:
        return 0
    far = 10**9
    dists = []
    for s in shelters:
        dist = [far] * len(cells)
        dist[s] = 0
        queue = deque([s])
        while queue:
            p = queue.popleft()
            for step in moves:
                q = step[p]
                if q >= 0 and dist[q] == far:
                    dist[q] = dist[p] + 1
                    queue.append(q)
        dists.append(dist)

    def heuristic(state):
        best = far
        def assign(i, used, worst):
            nonlocal best
            if i == len(state):
                best = worst
                return
            for k, dist in enumerate(dists):
                if not used >> k & 1:
                    w = max(worst, dist[state[i]])
                    if w < best:
                        assign(i + 1, used | 1 << k, w)

        assign(0, 0, 0)
        return best

    h = heuristic(start)
    assert h < far, "unsolvable region"
    cost = {start: 0}
    buckets = {h: [(0, start)]}  # estimated total --> (steps so far, state)
    f = h
    while buckets:
        bucket = buckets.get(f)
        if not bucket:
            buckets.pop(f, None)
            f += 1
            continue
        g, state = bucket.pop()
        if g > cost[state]:
            continue
        if g == f and heuristic(state) == 0:
            return g
        for d, step in enumerate(moves):
            occupied = set(state)
            # move the leading robot first so a line of robots moves together
            for p in (state if d in (0, 2) else reversed(state)):
                q = step[p]
                if q >= 0 and q not in occupied:
                    occupied.remove(p)
                    occupied.add(q)
            new = tuple(sorted(occupied))
            if g + 1 < cost.get(new, far):
                h = heuristic(new)
                if h < far:
                    cost[new] = g + 1
                    buckets.setdefault(g + 1 + h, []).append((g + 1, new))
    raise ValueError("unsolvable region")


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    with open(path) as f:
        text = f.read().replace("\r\n", "\n")
    product = 1
    for number, block in enumerate(text.split("\n\n"), 1):
        grid = [line.strip() for line in block.splitlines() if line.strip()]
        if grid:
            steps = solve_region(grid)
            print(f"region {number}: {steps}", file=sys.stderr)
            product *= steps
    print(product)


if __name__ == "__main__":
    main()
