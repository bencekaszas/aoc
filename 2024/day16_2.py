import networkx as nx 

grid = [list(x) for x in open('day16.in').read().strip().split('\n')]
rows = len(grid)
cols = len(grid[0]) 

dir = [(-1, 0), (0, -1), (1, 0), (0, 1)]

G = nx.DiGraph()

for i in range(rows):
    for j in range(cols):
        if grid[i][j] == 'S':
            S = (i,j, 3)
        if grid[i][j] == 'E':
            E = (i,j, 0)
        
        if grid[i][j] != '#':
            for z in range(4):
                G.add_node((i,j,z))

for r,c,d in G.nodes():
    dr,dc = dir[d]
    nr,nc = r + dr, c + dc
    if (nr,nc,d) in G.nodes():
        G.add_edge((r,c,d),(nr,nc,d), weight = 1)
    for z in range(4):
        if z == d:
            continue
        G.add_edge((r,c,d),(r,c,z), weight = 1000)
    
ans = set()
for path in nx.all_shortest_paths(G, source = S, target = E, weight = 'weight'):
    for r,c,d in path:
        ans.add((r,c))
print(len(ans))
           
        



