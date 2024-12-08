from collections import defaultdict
from itertools import combinations

grid = open('day08.in').read().strip().split('\n')

types = defaultdict(list)
n = len(grid)
m = len(grid[0])

for r in range(m):
    for c in range(n):
        if grid[r][c] != '.':
            types[grid[r][c]].append((r,c))

antinodes = set()

def can_create(a,b):
    update_1 = ((a[0] - b[0]),(a[1] - b[1]))
    update_2 = ((b[0] - a[0]),(b[1] - a[1]))
    point_1 = (a[0] + update_1[0],a[1] + update_1[1])
    point_2 = (b[0] + update_2[0],b[1] + update_2[1])    

    update_1_t,update_2_t = True,True
    while update_1_t or update_2_t:
        if 0 <= point_1[0] < m and 0 <= point_1[1] < n:
            antinodes.add(point_1)
            point_1 = (point_1[0] + update_1[0],point_1[1] + update_1[1])
        else:
            update_1_t = False
        if 0 <= point_2[0] < m and 0 <= point_2[1] < n:
            antinodes.add(point_2)
            point_2 = (point_2[0] + update_2[0],point_2[1] + update_2[1])
        else:
            update_2_t = False
        


for type in types:
    for ant in types[type]:
        antinodes.add(ant)
    for a,b in list(combinations(types[type],2)):
        can_create(a,b)
print(len(antinodes))



    