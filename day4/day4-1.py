def min_period(s):
    n = len(s)
    for p in range(1, n + 1):
        slots = {}
        ok = True
        for i, c in enumerate(s):
            if c == '?':
                continue
            r = i % p
            if slots.setdefault(r, c) != c:
                ok = False
                break
        if ok:
            return p
    return n  # unreachable, p = n always works

with open("input.txt") as f:
    lines = [l.strip() for l in f if l.strip()]

print(sum(min_period(l) for l in lines))
