import math
import numpy as np

data = [[int(n) for n in d.split()] for d in open('day02.txt').read().strip().split('\n')]

t = 0
f = 0
for d in data:
    dif = []
    tt = 0
    k = 0
    for i in range(1,len(d)):
        dif.append(d[i-1] - d[i])
        if abs(dif[-1]) > 3 or dif[-1] == 0:
            break
        elif i > 1 and math.copysign(1,dif[-1]) != math.copysign(1,dif[-2]):
            break
        else:
            tt += 1
    if tt == len(d) - 1 : t+=1
    
    for j in range(len(d)):
        nd = np.delete(d,j)
        dif = []
        tt = 0
        for i in range(1,len(nd)):
            dif.append(nd[i-1] - nd[i])
            if abs(dif[-1]) > 3 or dif[-1] == 0:
                break
            elif i > 1 and math.copysign(1,dif[-1]) != math.copysign(1,dif[-2]):
                break
            else:
                tt += 1
        if tt == len(nd) - 1 : k+=1
    if k > 0:  f+=1
print(t)
print(f)




