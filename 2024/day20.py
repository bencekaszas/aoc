from collections import deque, defaultdict, Counter
import copy

grid = [list(x) for x in open('day20.in').read().strip().split('\n')]
rows = len(grid)
cols = len(grid[0]) 

dir = [(-1, 0), (0, -1), (1, 0), (0, 1)]
dirr = [(-2, 0),(-1,1), (0, 2), (1, 1), (2, 0),(1,-1),(0,-2),(-1,-1)]
dir6 = [(-6, 0), (-5, -1), (-5, 1), (-4, -2), (-4, 2), (-3, -3), (-3, 3), (-2, -4), (-2, 4), (-1, -5), (-1, 5), (0, -6), (0, 6),  (1, -5), (1, 5), (2, -4), (2, 4), (3, -3), (3, 3), (4, -2), (4, 2), (5, -1), (5, 1), (6, 0)]

coords = []
for distance in range(2,21):
    
    all_dir = []
    # Iterate over possible x values
    for x in range(-distance, distance + 1):
        # Calculate the corresponding y values
        y1 = distance - abs(x)
        y2 = -y1
        
        # Add the points to the list
        all_dir.append((x, y1))
        if y1 != y2:  # Avoid duplicates
            all_dir.append((x, y2))
    
    coords.append(all_dir)

dir2 = set()
for d1 in dir:
    
    for d2 in dir:
        for d3 in dir:
            dd = (d1[0] + d2[0] + d3[0],d1[1] + d2[1] + d3[1])
            dir2.add(dd)
dir2 = list(dir2 - set(dir))
for i in range(rows):
    for j in range(cols):
        if grid[i][j] == 'S':
            S = (i,j)
        if grid[i][j] == 'E':
            E = (i,j)

Q = deque([])
Q.appendleft(S)
seen = set()

M = defaultdict(int)
M[S] = 0

while Q:
    r,c = Q.popleft()
    seen.add((r,c))
    if (r,c) == E:
        break
    for d in dir:
        dr,dc = d
        nr,nc = r + dr, c + dc
        if 0<=nr < rows and 0<= nc < cols and (nr,nc) not in seen:
            if grid[nr][nc] != '#':
                M[(nr,nc)] = M[(r,c)] + 1
                Q.append((nr,nc))


skips = []
for r,c in M.keys():

    for i,all_dir in enumerate(coords):
        skip = i + 2
        for d in all_dir:
            dr,dc = d
            nr,nc = r + dr, c + dc 
            if 0<=nr < rows and 0<= nc < cols: 
                if grid[nr][nc] != '#':
                    if (r,c) == (7,7):
                        print(nr,nc)
                        print( M[(nr,nc)], M[(r,c)])
                    if M[(nr,nc)] - M[(r,c)]- skip> 1:
                        skips.append(M[(nr,nc)] - M[(r,c)]-skip)

skips = [x for x in skips if x >= 100]      
print(len(skips))

           
        



