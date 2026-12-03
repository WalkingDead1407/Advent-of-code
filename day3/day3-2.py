import sys

def count_squares(lines):
    trees = {(r, c) for r, line in enumerate(lines) for c, ch in enumerate(line) if ch == '#'}
    n = 0
    for (r, c) in trees:
        for (r2, c2) in trees:
            dr, dc = r2 - r, c2 - c
            if dr > 0 and dc >= 0:
                if (r - dc, c + dr) in trees and (r2 - dc, c2 + dr) in trees:
                    n += 1
    return n

if __name__ == "__main__":
    print(count_squares(open(sys.argv[1]).read().split()))
