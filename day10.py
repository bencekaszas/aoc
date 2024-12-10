import numpy as np
from collections import deque,defaultdict

data = open('day10.in').read().strip().split('\n')

# up, right, down, left
d = [(-1,0),(0,1),(1,0),(0,-1)]

n = len(data)
m = len(data[0])

def search(start):
    ans = []
    p1 = set()
    queue = deque([[(0,start)]])
    while queue:
        current = queue.popleft()
        val, (r,c) = current[-1]
        if val == 9:
            ans.append(current)
            p1.add((r,c))
            continue
        for dr,dc in d:
            nr,nc = r+dr,c+dc
            if 0 <= nr < n and 0 <= nc < m:
                if int(data[nr][nc]) == (val + 1):
                    queue.append(current + [(val+1,(nr,nc))])
                    continue
    ret = set()            
    for a in ans:
        ret.add(tuple(a))
    return (len(p1),len(ret))             
                    
    
starts = []
ans1 = 0
ans2 = 0
for r in range(n):
    for c in range(m):
        if int(data[r][c]) == 0:
            starts.append((r,c))

for start in starts:
    a1,a2 = search(start)
    ans1 += a1
    ans2 += a2
    
print(ans1,ans2)
