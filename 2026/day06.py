from collections import defaultdict, deque, Counter
import math


data =open('2026/day06.txt').read().splitlines()

network = defaultdict(set)

for d in data:
    a,b = d.split('-')
    b = [int(b_) for b_ in b.split(',')]
    for pt in b:
        network[int(a)].add(pt)
        network[pt].add(int(a))
mid = int(math.sqrt(len(network.keys())))

counts = Counter() 
for values in network.values(): 
    counts.update(values)

c = sorted(counts.items(),key = lambda i: i[1])

## part 1
Q = [c[0][0]]

seen = set()
pasc = defaultdict(int)
pasc[Q[0]] = 1
found = False
while not found:
    if len(Q) == mid:
        found = True
    Q_ = []
    for pt in Q:
        for p in list(network[pt]):
            if p not in seen:
                Q_.append(p)
        for s in seen:
            if s in network[pt]:
                pasc[pt]+=pasc[s]
    seen = seen.union(set(Q))
    Q = list(set(Q_))
print(sorted(pasc.items(),key = lambda i: i[1])[-1][0])

## part 2

def find(coord, starts=[1,2,3]):
    d = []
    for i,start in enumerate(starts):
        d.append(100)
        Q = deque([(start,0)])
        seen = set()
        while Q:
            pt,dist = Q.popleft()
            if pt == coord:
                if dist < d[i-1]:
                    d[i-1] = dist
            if pt not in seen:
                for p in network[pt]:
                    Q.append((p,dist+1))
                seen.add(pt)
    return(d)


d = find(2026)

line = set()
for w in network.keys():
    d_ = find(w)
    if d_ == d:
        line.add(w)

print(line)
for p in line:
    print(find(p,[2026]))

## its 2 spots away from the edge, so by trilaterating and finding the line, it is 
## either 42,37 or 45,40