import numpy as np
import copy

data = [int(d) for d in open('day09.in').read().strip()]

file = []
for i,d in enumerate(data):
    if i % 2 == 0:
        file += ([str(i //2)] * d)
    else:
        file += (d * '.')

bfile = copy.deepcopy(file)
c = 0 
ans = 0

for i,e in enumerate(file): 
    if i > len(file) - c-1:
        break   
    if e != '.':
        ans += i * int(e)
    else:
        while bfile[-1] == '.':
            c+= 1
            bfile.pop()
        ans += i * int(bfile.pop())
        c += 1

print(ans)

    