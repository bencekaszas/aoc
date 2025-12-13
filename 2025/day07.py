from collections import defaultdict
#import matplotlib.pyplot as plt
#import networkx as nx
#G = nx.Graph()


data = open('2026/day07.txt').read().split('\n')

coords = defaultdict(list)

height = len(data)
width = len(data[0])

for h in range(height):
    for w in range(width):
        coords[data[h][w]].append((h,w))
        
Sh,Sw = coords['S'][0]

check = set([Sw])
c = 0
weights = defaultdict(int)
weights[(Sh,Sw)] = 1
weights[(1,Sw)] = 1

for h in range(1,height):
    #print("row ", data[h])
    for w in check.copy():
        if (h, w) in coords['|']:
            weights[(h+1,w)] += weights[(h,w)]
            continue
        elif (h, w) in coords['.']:
            coords['|'].append((h,w))
            coords['.'].remove((h,w))
            weights[(h+1,w)] = weights[(h,w)]
        elif (h, w) in coords['^']:
            c += 1
            if w < width:
                coords['|'].append((h,w + 1))
                weights[(h+1,w + 1)] += weights[(h,w)]
                check.add(w+1)
            if w > 0:
                coords['|'].append((h,w - 1))
                weights[(h+1,w - 1)] += weights[(h,w)]
                check.add(w-1)
            check.remove(w)
            
        #print("weights for ", (h,w))
cc = 0
for key in weights:
    if key[0] == height:
        cc += weights[key]
print(c,cc)

# for h in range(height):
#     row = ''
#     for w in range(width):
#         if (h,w) in weights:
#             row += str(weights[(h,w)])
#         else:
#             row += data[h][w]
#     print(row)