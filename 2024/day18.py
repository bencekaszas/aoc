import networkx as nx 
import matplotlib.pyplot as plt

blocks = [(int(x.split(',')[0]),int(x.split(',')[1])) for x in open('day18.in').read().strip().split('\n')]
rows = 71
cols = 71
print(blocks)
blocks 
dir = [(-1, 0), (0, -1), (1, 0), (0, 1)]

for k in range(1024,len(blocks)):
    G = nx.Graph()
    b = blocks[:k]

    for c in range(cols):
        for r in range(rows):
            if (c,r) not in b:
                G.add_node((c,r))

    for c,r in G.nodes():
        for d in dir:
            dc,dr = d
            nc,nr = c + dc, r + dr
            if (nc,nr) in G.nodes():
                G.add_edge((c,r),(nc,nr))
    
    print(b[-1])    
    path = nx.shortest_path(G,(0,0),(70,70))

        




