import numpy as np

lines = [l.split() for l in open("input.txt") if l.strip()]

names = set()
for w in lines:
    names.add(w[0])
    if w[2] == "between":
        names.update((w[3], w[5]))
    elif w[3] == "from":
        names.add(w[4])
idx = {n:i for i, n in enumerate(sorted(names))}

A = np.zeros((len(lines),len(idx)))
B = np.zeros((len(lines),2))
for r, w in enumerate(lines):
    n = idx[w[0]]
    if w[2] == "at":
        A[r,n]= 1
        B[r] = list(map(int,w[3].split(",")))
    elif w[3] == "from":
        A[r,n]+= 1
        A[r,idx[w[4]]]-= 1
        B[r] = list(map(int,w[2].split(",")))
    else:
        A[r,n]+= 2
        A[r,idx[w[3]]]-= 1
        A[r,idx[w[5]]]-= 1

sol = np.linalg.lstsq(A,B,rcond=None)[0]
print("max residual:",np.abs(A @ sol - B).max())

u,s,vt = np.linalg.svd(A)
rank = int((s>1e-9 *s[0]).sum())
null = vt[rank:]
ix = idx["X"]
print("X determined:",null.size == 0 or np.abs(null[:,ix]).max()<1e-9)

x,y = sol[ix]
print(f"{round(x)},{round(y)}")
