import heapq
import re
from collections import deque


def parse_input(filename="input.txt"):
    with open(filename, "r", encoding="utf-8") as f:
        lines = [line.rstrip("\r\n") for line in f]

    rooms = {}
    i = 0
    header_re = re.compile(r'^Room "(.)":\s*$')

    while i < len(lines):
        m = header_re.match(lines[i])
        if not m:
            i += 1
            continue
        room_name = m.group(1)
        i += 1

        while i < len(lines) and not lines[i].strip():
            i += 1
        rec_grid = []
        while i < len(lines) and lines[i].strip():
            rec_grid.append(lines[i].strip())
            i += 1
        # Read mundane layout grid
        while i < len(lines) and not lines[i].strip():
            i += 1
        mun_grid = []
        while i < len(lines) and lines[i].strip():
            mun_grid.append(lines[i].strip())
            i += 1

        rooms[room_name] = (rec_grid, mun_grid)
    return rooms


def build_level_0(rooms):
    dist = {}
    for name, (_, grid) in rooms.items():
        h, w = len(grid), len(grid[0])
        ports = {}  # (side, coord) -> (r, c)

        for c in range(w):
            if grid[0][c] == ".":
                ports[("T", c)] = (0, c)
            if grid[h - 1][c] == ".":
                ports[("B", c)] = (h - 1, c)
        for r in range(h):
            if grid[r][0] == ".":
                ports[("L", r)] = (r, 0)
            if grid[r][w - 1] == ".":
                ports[("R", r)] = (r, w - 1)

        coord_to_port = {pos: p for p, pos in ports.items()}
        room_dist = {p: {} for p in ports}

        for start_p, (sr, sc) in ports.items():
            q = deque([(sr, sc, 0)])
            seen = {(sr, sc)}
            while q:
                r, c, d = q.popleft()
                if (r, c) in coord_to_port and (r, c) != (sr, sc):
                    room_dist[start_p][coord_to_port[(r, c)]] = d
                for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < h and 0 <= nc < w and (nr, nc) not in seen and grid[nr][nc] == ".":
                        seen.add((nr, nc))
                        q.append((nr, nc, d + 1))

        dist[name] = room_dist
    return prune_ports(dist)


def prune_ports(dist):
    opp = {"T": "B", "B": "T", "L": "R", "R": "L"}
    changed = True
    while changed:
        changed = False
        # Collect active coordinates per side across all room types
        active = {"T": set(), "B": set(), "L": set(), "R": set()}
        for room_dist in dist.values():
            for (side, coord), targets in room_dist.items():
                if targets:
                    active[side].add(coord)

        for name, room_dist in dist.items():
            valid = {
                p
                for p, targets in room_dist.items()
                if targets and p[1] in active[opp[p[0]]]
            }
            if len(valid) != len(room_dist):
                changed = True
                dist[name] = {
                    p: {q: d for q, d in targets.items() if q in valid}
                    for p, targets in room_dist.items()
                    if p in valid
                }

    return dist


def build_subroom_graph(rec_grid, sub_dist):
    n = len(rec_grid)
    adj = {}
    def add_edge(u, v, w):
        adj.setdefault(u, []).append((v, w))
        adj.setdefault(v, []).append((u, w))

    # Internal shortest path edges inside each sub-room (undirected add once)
    for r in range(n):
        for c in range(n):
            r_dist = sub_dist[rec_grid[r][c]]
            for p, targets in r_dist.items():
                u = (r, c, p[0], p[1])
                for q, d in targets.items():
                    if p < q:
                        v = (r, c, q[0], q[1])
                        add_edge(u, v, d)

    # 1 step doorway edges between adjacent subrooms
    for r in range(n):
        for c in range(n):
            curr_ports = sub_dist[rec_grid[r][c]]
            if c + 1 < n:
                right_ports = sub_dist[rec_grid[r][c + 1]]
                for side, coord in curr_ports:
                    if side == "R" and ("L", coord) in right_ports:
                        add_edge((r, c, "R", coord), (r, c + 1, "L", coord), 1)
            if r + 1 < n:
                down_ports = sub_dist[rec_grid[r + 1][c]]
                for side, coord in curr_ports:
                    if side == "B" and ("T", coord) in down_ports:
                        add_edge((r, c, "B", coord), (r + 1, c, "T", coord), 1)

    return adj


def expand_level(rooms, sub_dist, sub_size):
    next_dist = {}
    for name, (rec_grid, _) in rooms.items():
        n = len(rec_grid)
        adj = build_subroom_graph(rec_grid, sub_dist)

        # Map internal subroom boundary nodes to outer boundary port id
        outer_to_node = {}
        for r in range(n):
            for c in range(n):
                for side, coord in sub_dist[rec_grid[r][c]]:
                    node = (r, c, side, coord)
                    if node not in adj:
                        continue
                    if r == 0 and side == "T":
                        outer_to_node[("T", c * sub_size + coord)] = node
                    elif r == n - 1 and side == "B":
                        outer_to_node[("B", c * sub_size + coord)] = node
                    elif c == 0 and side == "L":
                        outer_to_node[("L", r * sub_size + coord)] = node
                    elif c == n - 1 and side == "R":
                        outer_to_node[("R", r * sub_size + coord)] = node

        node_to_outer = {node: p for p, node in outer_to_node.items()}
        outer_ports = list(outer_to_node.keys())
        room_dist = {p: {} for p in outer_ports}
        for idx, start_p in enumerate(outer_ports):
            remaining = {outer_to_node[outer_ports[j]] for j in range(idx + 1, len(outer_ports))}
            if not remaining:
                break

            start_node = outer_to_node[start_p]
            pq = [(0, start_node)]
            best = {start_node: 0}
            while pq and remaining:
                d, u = heapq.heappop(pq)
                if d > best[u]:
                    continue
                if u in remaining:
                    remaining.remove(u)
                    target_p = node_to_outer[u]
                    room_dist[start_p][target_p] = d
                    room_dist[target_p][start_p] = d
                    if not remaining:
                        break
                for v, w in adj[u]:
                    nd = d + w
                    if nd < best.get(v, float("inf")):
                        best[v] = nd
                        heapq.heappush(pq, (nd, v))

        next_dist[name] = room_dist
    return prune_ports(next_dist)


def solve(filename="input.txt", expansions=8):
    rooms = parse_input(filename)
    _, sample_mun = next(iter(rooms.values()))
    n = len(rooms["T"][0])
    m = len(sample_mun)

    # Level 0 = mundane; levels 1..expansions = intermediate recursive levels
    dist = build_level_0(rooms)
    sub_size = m
    for _ in range(expansions):
        dist = expand_level(rooms, dist, sub_size)
        sub_size *= n

    # Final level (expansions + 1): single-source Dijkstra on root room 'T'
    rec_grid = rooms["T"][0]
    adj = build_subroom_graph(rec_grid, dist)
    pq = []
    best = {}
    targets = set()
    for r in range(n):
        for side, coord in dist[rec_grid[r][0]]:
            if side == "L":
                node = (r, 0, "L", coord)
                if node in adj:
                    best[node] = 0
                    heapq.heappush(pq, (0, node))
        for side, coord in dist[rec_grid[r][n - 1]]:
            if side == "R":
                node = (r, n - 1, "R", coord)
                if node in adj:
                    targets.add(node)

    while pq:
        d, u = heapq.heappop(pq)
        if d > best[u]:
            continue
        if u in targets:
            return d
        for v, w in adj[u]:
            nd = d + w
            if nd < best.get(v, float("inf")):
                best[v] = nd
                heapq.heappush(pq, (nd, v))

    return -1


if __name__ == "__main__":
    print(solve("input.txt", expansions=8))
