from collections import Counter

p = 'roygbv'
program =open("program.txt").read().strip()

def solve(program):
    cnt = Counter(program)
    cur = total = 0
    for _ in range(len(program)):
        best = None
        for c in cnt:
            if cnt[c] > 0:
                d = (p.index(c) - cur) % 6 or 6
                if best is None or d > best[0]:
                    best = (d, c)
        d, c = best
        total += d
        cnt[c] -= 1
        cur = p.index(c)
    return total

print(solve(program))
