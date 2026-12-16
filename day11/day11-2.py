import sys

INF = float("inf")
lines = [l.split() for l in sys.stdin if l.strip()]
ranges = [(2026, 2026)]

def clip(rs, low, high):
    return [(max(a, low), min(b, high)) for a, b in rs
            if max(a, low) <= min(b, high)]

def merge(rs):
    out = []
    for a, b in sorted(rs):
        if out and a <= out[-1][1] + 1:  # overlapping or touching
            out[-1] = (out[-1][0], max(out[-1][1], b))
        else:
            out.append((a, b))
    return out

for i, t in enumerate(reversed(lines), 1):
    # undo the instruction as if it ran
    if t[2] == "acc":
        X = int(t[4])
        ran = [(a - X, b - X) for a, b in ranges]
    else:
        X = int(t[2])
        ran = [(X - b, X - a) for a, b in ranges]

    skipped = []
    if len(t) > 5:
        op, limit = t[-2], int(t[-1])
        if op == "<":
            ran = clip(ran, -INF, limit - 1)
            skipped = clip(ranges, limit, INF)
        else:
            ran = clip(ran, limit + 1, INF)
            skipped = clip(ranges, -INF, limit)

    ranges = merge(ran + skipped)
    if i % 100 == 0:
        print(f"{i}/{len(lines)} lines, {len(ranges)} ranges", file=sys.stderr)

print(sum(b - a + 1 for a, b in ranges))
