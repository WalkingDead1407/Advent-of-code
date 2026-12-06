import sys
from collections import deque, defaultdict

def solve(text):
    adj = defaultdict(set)
    for line in text.strip().splitlines():
        a, rest = line.strip().split("-")
        for b in rest.split(","):
            adj[a].add(b)
            adj[b].add(a)

    corners = [n for n, nb in adj.items() if len(nb) == 2]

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

    dists = [bfs(c) for c in corners]
    return min(adj, key=lambda n: max(d[n] for d in dists))

print(solve(sys.stdin.read()))
