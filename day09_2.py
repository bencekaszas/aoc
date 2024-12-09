import numpy as np
import copy
from collections import deque

data = [int(d) for d in open('day09.in').read().strip()]

file = []
files = []
dots = []
for i,d in enumerate(data):
    if i % 2 == 0:
        file += ([str(i //2)] * d)
        files.append([str(i //2)] * d)
    else:
        dots.append([len(file),len(file)-1 + d])
        file += (d * '.')
        files.append(d * ['.'])


#print(file)
#print(dots)
bfile = [x for x in files if x != []]
bfile = [x for x in bfile if x[0] != '.']
#print(bfile)


n = len(file)
buffer = 0
moved = False
moved_to = []
ans = 0
for i in range(1,n):
    if bfile == []:
        ans += (n-i) * int(file[-i])

    elif buffer == 0:
        moved = False
        if file[-i] == '.': 
            continue
        m = len(bfile[-1])
        if n-i in moved_to:
            #print("moved here",n-i+1)
            ans += (n-i) * int(file[-i])
            continue
        for j,dot in enumerate(dots[:-1]):
            if n-i < dot[0]:
                continue
            k = dot[1]- dot[0] + 1
            if k < m:
                continue
            elif k == m:
                file[dot[0]:dot[1]+1] = bfile.pop()
                for to in range(dot[0],dot[1]+1):
                    moved_to.append(to)
                dots.remove(dot)
                file[-i] = '.'

                moved = True
                buffer = m-1

                break
            else:
                file[dot[0]:dot[0]+m] = bfile.pop()
                for to in range(dot[0],dot[0]+m):
                    moved_to.append(to)
                file[-i] = '.'
                dots = dots[:j] + [[dot[0]+m,dot[1]]] + dots[j+1:]
                moved = True
                buffer = m-1

                break
        else:
            ans += (n-i) * int(file[-i])
            buffer = m-1
            bfile.pop()
                
    else:
        if moved:
            file[-i] = '.'
            buffer -= 1
        else:    
            ans += (n-i) * int(file[-i])
            buffer -= 1
    #print(file)
    #print(i)
    #print(file[-i])
    #print(bfile) 
    #print(dots)
    #print(ans, buffer)
    #print("moved ones", moved_to)

print(ans)

    