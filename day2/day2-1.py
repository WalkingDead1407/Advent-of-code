a='roygbv'
b=total=0
program = open("program.txt").read().strip()
for i in program:
    n= a.index(i)
    total += (n - b) % 6 or 6
    b=n
print (total)
