from math import isqrt

def char_at(seed, p):
    m = len(seed)
    while p >= m:
        N = max(1, (isqrt(8*(p-m)+1)-1)//2-1)
        while m+N*(N+1)//2<= p:
            N += 1
        while N>1 and m+(N-1)*N//2>p:
            N -= 1
        prev_len = m+(N-1)*N//2
        k = p - prev_len# offset inside the appended block
        p = (2*N-2)-k# source position (reversed copy)
    return seed[p]

def solve(seed, start, length):
    return ''.join(char_at(seed, start-1+i) for i in range(length))

OFFSET = 100000000000000
print(solve("rbpvndfg",OFFSET+1626,16))
