pos = {}
lines = [l.split() for l in open("input.txt") if l.strip()]

while "SHOVEL" not in pos:
    for w in lines:
        name = w[0]
        if w[2] == "at":
            x,y = map(int, w[3].split(","))
            pos[name] = (x, y)
        elif w[3] == "from" and w[4] in pos:
            dx,dy = map(int, w[2].split(","))
            pos[name] = (pos[w[4]][0] + dx, pos[w[4]][1] + dy)
        elif w[2] == "between" and w[3] in pos and w[5] in pos:
            (x1,y1), (x2,y2) = pos[w[3]], pos[w[5]]
            pos[name] = ((x1+x2) / 2, (y1+y2) / 2)

x, y = pos["SHOVEL"]
print(f"{int(x)},{int(y)}")
