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
    return n

with open("input.txt") as f:
    barcode = "".join(f.read().split())  # strip all newlines/whitespace

print(min_period(barcode))
