import sys
from collections import deque

def bfs(grid, start):
    dist = {start: 0}
    queue = deque([start])
    while queue:
        r, c = queue.popleft()
        for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if (0 <= nr < len(grid) and 0 <= nc < len(grid[nr])
                    and grid[nr][nc] != "#" and (nr, nc) not in dist):
                dist[nr, nc] = dist[r, c] + 1
                queue.append((nr, nc))
    return dist

def hungarian(cost):
    n, m = len(cost), len(cost[0])
    u, v = [0] * (n + 1), [0] * (m + 1)
    match, way = [0] * (m + 1), [0] * (m + 1)
    for i in range(1, n + 1):
        match[0], j0 = i, 0
        minv = [float("inf")] * (m + 1)
        used = [False] * (m + 1)
        while match[j0]:
            used[j0] = True
            i0, delta = match[j0], float("inf")
            for j in range(1, m + 1):
                if not used[j]:
                    cur = cost[i0 - 1][j - 1] - u[i0] - v[j]
                    if cur < minv[j]:
                        minv[j], way[j] = cur, j0
                    if minv[j] < delta:
                        delta, j1 = minv[j], j
            for j in range(m + 1):
                if used[j]:
                    u[match[j]] += delta
                    v[j] -= delta
                else:
                    minv[j] -= delta
            j0 = j1
        while j0:
            match[j0] = match[way[j0]]
            j0 = way[j0]
    return sum(cost[match[j] - 1][j - 1] for j in range(1, m + 1) if match[j])


def solve_region(grid):
    cells = [(r, c, ch) for r, row in enumerate(grid) for c, ch in enumerate(row)]
    robots = [(r, c) for r, c, ch in cells if ch == "@"]
    shelters = [(r, c) for r, c, ch in cells if ch == "S"]
    if not robots:
        return 0
    assert len(shelters) >= len(robots), "not enough shelters"
    big = 10**9
    cost = []
    for robot in robots:
        dist = bfs(grid, robot)
        cost.append([dist.get(s, big) for s in shelters])
    total = hungarian(cost)
    assert total < big, "some robot cannot reach a shelter"
    return total


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    with open(path) as f:
        text = f.read().replace("\r\n", "\n")
    product = 1
    for block in text.split("\n\n"):
        grid = [line.strip() for line in block.splitlines() if line.strip()]
        if grid:
            product *= solve_region(grid)
    print(product)

if __name__ == "__main__":
    main()
