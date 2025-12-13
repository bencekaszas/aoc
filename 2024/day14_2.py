from collections import deque, defaultdict
from math import prod

data = open('day14.in').read().strip().split('\n')

rows = 103
#103
cols = 101
#101

d = [(-1,0),(0,1),(1,0),(0,-1)]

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

def tree(states):
    ps = [p for p,v in states]
    #print(ps)
    #print(ps[0][0],ps[0][1])
    full = defaultdict(set)
    for p in ps:
        seen = set([p])
        Q = deque([p])
        while Q:
            p = Q.popleft()
            #print(p)
            for dd in d:
                np = (p[0] + dd[0], p[1] + dd[1])
                if 0 <= np[0] < cols and 0 <= np[1] < rows:
                    if np in ps and np not in seen:
                        seen.add(np)
                        Q.append(np)
        full[p] = seen
    return any(len(v) >= 20 for v in full.values())
        


t = 0
while not tree(states):
    #print("hey")
    for i,(p,v) in enumerate(states):
        states[i] = (sim((p,v), 1),v)
    print(t)
    t += 1



for r in range(rows):
    for c in range(cols):
        ps = [p for p,v in states]
        if (c,r) in ps:
            print(ps.count((c,r)),end="")
        else:
            print(".",end="")
    print()

print(t)

    
    

#print(quad)
#print(prod(quad.values()))
#print(states)