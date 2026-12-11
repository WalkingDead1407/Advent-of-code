import sys
from pysat.solvers import Cadical153

COST = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13}
FIXED = {
    '|': {'U', 'D'}, '-': {'L', 'R'},
    'F': {'D', 'R'}, '7': {'D', 'L'},
    'L': {'U', 'R'}, 'J': {'U', 'L'},
}
SHAPE = {frozenset(v): k for k, v in FIXED.items()}
DIRS = {'U': (-1, 0),'D': (1, 0), 'L': (0, -1), 'R': (0, 1)}


def solve(grid):
    h, w = len(grid), len(grid[0])
    cells = [(r, c) for r in range(h) for c in range(w) if grid[r][c] != '#']
    cellset = set(cells)

    # One variable per edge between two adjacent non-obstruction cells
    var = {}
    def edge(a, b):
        return var.get((a, b) if a < b else (b, a))
    for (r, c) in cells:
        for a, b in (((r, c), (r + 1, c)), ((r, c), (r, c + 1))):
            if b in cellset:
                var[(a, b)] = len(var) + 1

    s = Cadical153()
    for cell in cells:
        r, c = cell
        inc = {}
        for d, (dr, dc) in DIRS.items():
            nb = (r + dr, c + dc)
            if nb in cellset:
                inc[d] = edge(cell, nb)

        # Exactly two edges: forbid every assignment with a different count
        ds = list(inc)
        for mask in range(1 << len(ds)):
            on = [ds[i] for i in range(len(ds)) if mask >> i & 1]
            if len(on) != 2:
                s.add_clause([(-inc[d] if d in on else inc[d]) for d in ds])
        if len(ds) < 2:
            raise ValueError(f"cell {cell} cannot have two connections")

        # Fixed tiles dictate their exact directions
        ch = grid[r][c]
        if ch in FIXED:
            for d in DIRS:
                if d in FIXED[ch]:
                    s.add_clause([inc[d]] if d in inc else [])
                elif d in inc:
                    s.add_clause([-inc[d]])

    while True:
        if not s.solve():
            raise ValueError("no solution")
        model = set(x for x in s.get_model() if x > 0)
        adj = {cell: [] for cell in cells}
        for (a, b), v in var.items():
            if v in model:
                adj[a].append(b)
                adj[b].append(a)

        # Find connected components (each is a loop)
        seen, comps = set(), []
        for cell in cells:
            if cell in seen:
                continue
            comp, stack = set(), [cell]
            while stack:
                x = stack.pop()
                if x in comp:
                    continue
                comp.add(x)
                stack.extend(adj[x])
            seen |= comp
            comps.append(comp)

        if len(comps) == 1:
            break
        # Forbid each sub-loop: at least one edge must leave its cell set
        for comp in comps:
            s.add_clause([v for (a, b), v in var.items()
                          if (a in comp) != (b in comp)])

    total = 0
    for (r, c) in cells:
        dirs = frozenset(d for d, (dr, dc) in DIRS.items()
                         if (r + dr, c + dc) in adj[(r, c)])
        total += COST[SHAPE[dirs]] * (1 + r + 1000 * c)
    return total


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    with open(path) as f:
        grid = [line.rstrip("\n") for line in f if line.strip()]
    print(solve(grid))
