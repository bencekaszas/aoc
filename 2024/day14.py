from collections import defaultdict
from math import prod
from statistics import variance

data = open('day14.in').read().strip().split('\n')

rows = 103
#103
cols = 101
#101

states = []
for line in data:
    p, v = line.split(' ')
    p = (int(p.split(',')[0].split('=')[1]),int(p.split(',')[1]))
    v = (int(v.split(',')[0].split('=')[1]),int(v.split(',')[1]))
    states.append((p,v))

def sim(state, t):
    p, v = state
    
    for tt in range(t):
        nc,nr = p[0] + v[0], p[1] + v[1]
        if nc < 0 or nc >= cols:
            if nc < 0:
                nc = cols + nc
            else:
                nc = nc - cols
        
        if nr < 0 or nr >= rows:
            if nr < 0:
                nr = rows + nr
            else:
                nr = nr - rows

        p = (nc, nr) 
    return p
    
for i,(p,v) in enumerate(states):
    states[i] = (sim((p,v), 6587),v)



quad = defaultdict(int)
for r in range(rows):
    for c in range(cols):
        ps = [p for p,v in states]
        if (c,r) in ps:
            if c in range(cols//2) and r in range(rows//2):
                quad["q1"] += ps.count((c,r))
            elif c in range(cols//2 + 1,cols) and r in range(rows//2):
                quad["q2"] += ps.count((c,r))
            elif c in range(cols//2) and r in range(rows//2 + 1,rows):
                quad["q3"] += ps.count((c,r))
            elif c in range(cols//2 + 1,cols) and r in range(rows//2 + 1,rows):
                quad["q4"] += ps.count((c,r))

print(quad)
print(prod(quad.values()))
print(states)

for r in range(rows):
    for c in range(cols):
        ps = [p for p,v in states]
        if (c,r) in ps:
            print(ps.count((c,r)),end="")
        else:
            print(".",end="")
    print()

print(variance([p[0] for p,v in states]),variance([p[1] for p,v in states]))