from collections import defaultdict

data = open('2026/day03.txt').read().split('\n')

points = []
dist = defaultdict(defaultdict)
hline = defaultdict(set)
wline = defaultdict(set)
height = len(data)
width = len(data[0])

for h in range(height):
    for w in range(width):
        if data[h][w] == '#':
            points.append((h,w))

for (h1,w1) in points:
    for (h2,w2) in points:
        if (h1,w1) != (h2,w2):
            if h1 == h2:
                hline[(h1,w1)].add((h2,w2))
            if w1 == w2:
                wline[(h1,w1)].add((h2,w2))

tot = 0
checked = set()
for (h1,w1) in points:
    checked.add((h1,w1))
    for (h2,w2) in hline[(h1,w1)]:
        if (h2,w2) in checked:
            continue
        else:
            if (h1+(w2-w1),w1) in wline[(h1,w1)] and (h1+(w2-w1),w1) not in checked:
                if (h1+(w2-w1),w2) in points and (h1+(w2-w1),w2) not in checked:
                    tot+=1
            elif (h1-(w2-w1),w1) in wline[(h1,w1)] and (h1-(w2-w1),w1) not in checked:
                if (h1-(w2-w1),w2) in points and (h1-(w2-w1),w2) not in checked:
                    tot+=1
    
print(tot)


tot = 0
checked = set()
for i,(h1,w1) in enumerate(points):
    checked.add((h1,w1))
    checked2=set()
    for (h2,w2) in points[i:]:
        if (h2,w2) in checked:
            continue
        else:
            if (h1+(w2-w1),w1- (h2-h1)) in points and (h1+(w2-w1),w1- (h2-h1)) not in checked2 and (h1+(w2-w1),w1- (h2-h1)) not in checked:
                if (h2+(w2-w1),w2- (h2-h1)) in points and (h2+(w2-w1),w2- (h2-h1)) not in checked2 and (h2+(w2-w1),w2- (h2-h1)) not in checked:
                    p1,p2,p3,p4 = (h1,w1),(h2,w2),(h1+(w2-w1),w1-(h2-h1)), (h2+(w2-w1),w2-(h2-h1))
                    checked2.add((h2,w2))   
                    tot+=1
            elif (h1-(w2-w1),w1+ (h2-h1)) in points and (h1-(w2-w1),w1+ (h2-h1)) not in checked2  and (h1-(w2-w1),w1+ (h2-h1)) not in checked:
                if (h2-(w2-w1),w2+ (h2-h1) ) in points and (h2-(w2-w1),w2+ (h2-h1)) not in checked2 and (h2-(w2-w1),w2+ (h2-h1)) not in checked:
                    p1,p2,p3,p4 = (h1,w1),(h2,w2),(h1-(w2-w1),w1+(h2-h1)), (h2-(w2-w1),w2+(h2-h1))
                    checked2.add((h2,w2))   
                    tot+=1

print(tot)
