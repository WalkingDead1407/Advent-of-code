import sys

DIRS = {'U': (-1, 0),'D': (1, 0),'L': (0, -1),'R': (0, 1)}
OPP = {'U': 'D','D': 'U','L': 'R','R': 'L'}

CONN = {
    '|': {'U','D'},
    '-': {'L','R'},
    'F': {'D','R'},
    '7': {'D','L'},
    'L': {'U','R'},
    'J': {'U','L'},
    '#': set(),
}
COST = {'|': 2,'-': 3,'F': 5,'7': 7,'L': 11,'J': 13}


def solve(grid):
    h,w = len(grid),len(grid[0])
    # Possible shapes for each cell
    cand = [[set(COST) if ch == '.' else {ch} for ch in row] for row in grid]

    def get(r, c):
        if 0 <= r<h and 0 <= c<w:  # out of bounds behaves like an obstruction
            return cand[r][c]
        return {'#'}

    changed = True
    while changed:
        changed = False
        for r in range(h):
            for c in range(w):
                if len(cand[r][c]) <= 1:
                    continue
                for shape in list(cand[r][c]):
                    ok = True
                    for d, (dr,dc) in DIRS.items():
                        pointing = d in CONN[shape]
                        # some neighbour shape must agree on whether it connects back toward this cell.
                        if not any((OPP[d] in CONN[n]) == pointing
                                   for n in get(r+dr,c+dc)):
                            ok = False
                            break
                    if not ok:
                        cand[r][c].discard(shape)
                        changed = True

    total = 0
    for r in range(h):
        for c in range(w):
            if len(cand[r][c]) == 1:
                s = next(iter(cand[r][c]))
                if s in COST:
                    total += COST[s]*(1+r+1000*c)
    return total


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv)>1 else "input.txt"
    with open(path) as f:
        grid = [line.rstrip("\n") for line in f if line.strip()]
    print(solve(grid))
