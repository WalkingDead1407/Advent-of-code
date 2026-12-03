import sys

def count_squares(lines):
    g = [[ch == '#' for ch in line] for line in lines]
    R, C = len(g), len(g[0])
    n = 0
    for r in range(R):
        for c in range(C):
            if not g[r][c]:
                continue
            for s in range(1, min(R - r, C - c)):
                if g[r][c + s] and g[r + s][c] and g[r + s][c + s]:
                    n += 1
    return n

if __name__ == "__main__":
    print(count_squares(open(sys.argv[1]).read().split()))
