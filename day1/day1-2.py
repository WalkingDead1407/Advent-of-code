from collections import Counter
from math import prod

with open("input.txt") as f:
    ids = [line.strip() for line in f if line.strip()]

counts = Counter(ids)
ranked = counts.most_common()

bottom3 = ranked[-3:]
print("Least common:", bottom3)
print( prod(int(i) for i, _ in bottom3))

print("Next after top 3:", ranked[3:5])
print("Next before bottom 3:", ranked[-5:-3])
