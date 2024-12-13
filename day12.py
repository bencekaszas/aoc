from collections import deque,defaultdict

data = [[dd for dd in d] for d in open('day12.in').read().strip().split('\n')]

R = len(data)
C = len(data[0])

d = [(-1,0),(0,1),(1,0),(0,-1)]
pd = [[(0,1),(0,-1)],[(-1,0),(1,0)],[(0,1),(0,-1)],[(-1,0),(1,0)]]

ans = 0
ans2 = 0
seen = set()
blocks = []
for r in range(R):
    for c in range(C):
        if (r,c) not in seen:
            seen.add((r,c))
            current = data[r][c]
            block = defaultdict(int)
            block[(r,c)] = 4
            edges = defaultdict(list)
            edges[(r,c)] = d.copy()
            queue = deque([(r,c)])
            while queue:
                rr,cc = queue.popleft()
                for dr,dc in d:
                    nr,nc = rr+dr,cc+dc
                    if 0 <= nr < R and 0 <= nc < C:
                        if data[nr][nc] == current:
                            block[(rr,cc)] -= 1
                            edges[(rr,cc)].remove((dr,dc))
                            if (nr,nc) not in seen:
                                seen.add((nr,nc))
                                block[(nr,nc)] = 4
                                edges[(nr,nc)] = d.copy()
                                queue.append((nr,nc))
            
            
            #print(current,block)
            #print(edges)
            orient = defaultdict(list)
            for dd in d:
                for e in edges:
                    if dd in edges[e]:
                        orient[dd].append(e)
            #print(orient)   
            
            a = 0
            for i,dd in enumerate(d):
                s = set()
                for o in orient[dd]:
                    if o not in s:
                        #print("First",o)
                        s.add(o)
                        a += 1
                        q = deque([o])
                        while q:
                            rr,cc = q.popleft()
                            #print(rr,cc)
                            for dr,dc in pd[i]:
                                nr,nc = rr+dr,cc+dc
                                #print(nr,nc)
                                if (nr,nc) in orient[dd] and (nr,nc) not in s:
                                    s.add((nr,nc))
                                    q.append((nr,nc))
                            
                                
            ans2 += a * len(block)
            ans += sum(block.values()) * len(block)
            
            
print(ans)
print(ans2)