acc = 2026

for line in open("input.txt"):
    t = line.split()
    if not t:
        continue
    if len(t) > 5:
        op, limit = t[-2], int(t[-1])
        if not (acc < limit if op == "<" else acc > limit):
            continue
    if t[2] == "acc":
        acc += int(t[4])
    else:
        acc = int(t[2]) - acc

print(acc)
