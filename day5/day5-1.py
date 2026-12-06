import re

def press(v, b):
    s = str(v)
    if b == "oct":
        return int(oct(v)[2:])
    if b == "bksp":
        return int(s[:-1]) if len(s) > 1 else 0
    if b.startswith("*"):
        return v * int(b[1:])
    if b.startswith("/"):
        return v // int(b[1:])
    if "->" in b:
        a, c = b.split("->")
        return int(s.replace(a, c))
    return int(b) if v == 0 else int(s + b)

text = open("input.txt").read()
buttons = re.findall(r"\[([^\]]+)\]", text)

reached = {0}
frontier = {0}
for _ in range(3):
    frontier = {press(v, b) for v in frontier for b in buttons}
    reached |= frontier

print(sum(reached))
