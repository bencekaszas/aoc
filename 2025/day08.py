import math
import numpy as np
import tqdm

data = [[int(x) for x in d.split(',')] for d in open('2026/day08.txt').read().split('\n')]
n = len(data)


def distance(p,q):
    return math.sqrt((p[0]-q[0])**2 + (p[1]-q[1])**2  + (p[2]-q[2])**2 )

dists = np.ndarray((n,n))
dists_dict = {}
for i in range(n):
    for j in range(n):
        dists[i,j] = distance(data[i],data[j])
        if i != j:
            dists_dict[(i,j)] = dists[i,j]

clusters = {}
for i in range(n):
    clusters[i] = set([i])

distances = sorted(list(set(dists_dict.values())))

i = 0
while len(clusters[0]) < n:
    lowest = distances[i]
    #a,b = [d for d in dists_dict if dists_dict[d] == lowest][0]
    a,b = list(dists_dict.keys())[list(dists_dict.values()).index(lowest)]
    
    print((a,b), lowest)
    print(data[a], data[b], len(clusters[0]))
    if a not in clusters[b]:
        for conn in clusters[a]:
            
            clusters[conn] = clusters[a].union(clusters[b])
        for conn in clusters[b]:
            clusters[conn] = clusters[b].union(clusters[a])
    i += 1
    
    
print(data[a][0] * data[b][0])    


clusts = sorted([len(s) for s in list(set(frozenset(item) for item in clusters.values()))], reverse=True)

#print(clusts[0] *clusts[1]*clusts[2] )
