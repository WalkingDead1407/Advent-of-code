def solve(seed, start, length):
    s = list(seed)
    need = start-1+length
    n = 1
    while len(s) < need:
        s.extend(reversed(s[n-1:2*n-1]))
        n += 1
    return ''.join(s[start-1:start-1+length])

print(solve("rbpvndfg", 1626, 16))     # your input -> gfdnbpnvpfdnvrgf
