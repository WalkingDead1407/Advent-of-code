import re
from collections import deque

LIMIT = 9999

def press(v, b):
    s = str(v)
    if b == "oct":
        r = int(oct(v)[2:])
    elif b == "bksp":
        r = int(s[:-1]) if len(s) > 1 else 0
    elif b.startswith("*"):
        r = v * int(b[1:])
    elif b.startswith("/"):
        r = v // int(b[1:])
    elif "->" in b:
        a, c = b.split("->")
        r = int(s.replace(a, c))
    else:
        r = int(b) if v == 0 else int(s + b)
    return v if r > LIMIT else r

text = open("input.txt").read()
buttons = re.findall(r"\[([^\]]+)\]", text)

seen = {0}
queue = deque([0])
while queue:
    v = queue.popleft()
    for b in buttons:
        n = press(v, b)
        if n not in seen:
            seen.add(n)
            queue.append(n)

print(sum(seen))
