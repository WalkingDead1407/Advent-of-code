import sys
from collections import deque, defaultdict
from math import isqrt

def solve(text, targets, query):
    adj = defaultdict(set)
    for line in text.strip().splitlines():
        a, rest = line.strip().split("-")
        for b in rest.split(","):
            adj[a].add(b)
            adj[b].add(a)

    N = isqrt(len(adj))
    assert N * N == len(adj)

    def bfs(src):
        dist = {src: 0}
        q = deque([src])
        while q:
            u = q.popleft()
            for v in adj[u]:
                if v not in dist:
                    dist[v] = dist[u] + 1
                    q.append(v)
        return dist

    corners = [n for n, nb in adj.items() if len(nb) == 2]
    A = corners[0]
    dA = bfs(A)
    B = next(c for c in corners if dA[c] == N - 1)
    dB = bfs(B)

    local = {}
    for n in adj:
        y = (dA[n] + dB[n] - (N - 1)) // 2
        x = dA[n] - y
        local[n] = (x, y)
    transforms = [
        lambda x, y: (x, y),lambda x, y: (-x, y),
        lambda x, y: (x, -y),lambda x, y: (-x, -y),
        lambda x, y: (y, x),lambda x, y: (-y, x),
        lambda x, y: (y, -x),lambda x, y: (-y, -x),
    ]

    for t in transforms:
        tx, ty = t(*local["1"])
        ox, oy = targets["1"][0] - tx, targets["1"][1] - ty
        def place(n):
            px, py = t(*local[n])
            return (px + ox, py + oy)
        if all(place(k) == v for k, v in targets.items()):
            return place(query)
    raise RuntimeError("no orientation matches")

if __name__ == "__main__":
    text = sys.stdin.read()
    targets = {"1": (47, 30), "2": (29, 59), "3": (56, 35)}
    x, y = solve(text, targets, "2026")
    print(f"{x},{y}")
