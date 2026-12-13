from collections import defaultdict
from functools import cache
from itertools import product


data = open('2026/day12.txt').read().split("Room ")[1:]

entry = {"l":"r","u":"d","r":"l","d":"u",}

recs = defaultdict()
muns = defaultdict()
for d in data:
    room, rec, mun = d.strip().split("\n\n")
    room = room.split("\"")[1]
    rec,mun = rec.splitlines(),mun.splitlines()
    recs[room] = rec
    muns[room] = mun


@cache
def distance(direction, room):
    grid = muns[room]
    coords = defaultdict()
    paths = set()
    height = len(grid)
    width = len(grid[0])
    for h in range(height):
        for w in range(width):
            coords[(h,w)] = grid[h][w]
            if grid[h][w] == ".":
                paths.add((h,w))

    l,u,r,d =  (height//2,0),(0,width//2),(height//2,width-1),(height-1,width//2)
    match direction:
        case "l":
            start = l
        case "u":
            start = u
        case "r":
            start = r
        case "d":
            start = d
    
    Q = [start]
    cost = defaultdict()
    cost[start] = 1 
    while Q:
        current = Q.pop()
        x,y = current
        next=[]
        for dd in [-1,1]:
            if (x,y+dd) in paths:
                next.append((x,y+dd))
            if (x+dd,y) in paths:
                next.append((x+dd,y))
        for n in next:
            if n not in cost:
                cost[n] =  cost[current] + 1
                Q.append(n)
    
    out = {}

    for name,door in zip(["l","u","r","d"],[l,u,r,d]):
        if name != direction:
            if door in cost:
                out[name] = cost[door]
    return out

@cache
def solve(direction,room,depth):
    #print("CALL to SOLVE",direction,enter,room,depth)
    grid = recs[room]
    coords = defaultdict()
    edges = defaultdict(list)
    height = len(grid)
    width = len(grid[0])
    for h in range(height):
        for w in range(width):
            coords[(h,w)] = grid[h][w]
            if h == 0:
                edges["u"].append((h,w))
            if h == height-1:
                edges["d"].append((h,w))
            if w == 0:
                edges["l"].append((h,w))
            if w == width-1:
                edges["r"].append((h,w))   
    # start node connecting to edge
    l,u,r,d =  (height//2,0),(0,width//2),(height//2,width-1),(height-1,width//2)
    match direction:
        case "l":
            start = l
        case "u":
            start = u
        case "r":
            start = r
        case "d":
            start = d
    sx,sy = start
    Q = [(sx,sy,direction)]
    cost = defaultdict()
    if depth == 1:
        cost[(sx,sy,direction)] = 1 
    else:
        cost[(sx,sy,direction)] = 0 
    out = defaultdict(list)
    # dijkstra
    while Q:
        current = Q.pop()
        x,y,dir = current

        if depth == 1:
            dists = distance(dir,coords[(x,y)])
        else:
            dists = solve(dir,coords[(x,y)],depth = depth-1)


        # check for edge
        for edir in set(["l","u","r","d"]) - {direction}:
            if (x,y) in edges[edir]:
                #print((x,y),dists.keys())
                if edir in dists:
                    if depth == 1:
                        out[edir].append(cost[current]+dists[edir]-1)
                    else:
                        out[edir].append(cost[current]+dists[edir][0])             


        next=[]
        for ddir, dd in zip(["l","u","r","d"],[(0,-1),(-1,0),(0,1),(1,0)]):
            dx,dy = dd
            if (x+dx,y+dy) in coords and ddir in dists:
                next.append((ddir,(x+dx,y+dy)))
        for ddir,n in next:
            #print("going",ddir,current,n)
            if depth == 1:
                new_cost = cost[current] + dists[ddir]
            else:
                 new_cost = cost[current] + dists[ddir][0]
            if (n[0],n[1],ddir) not in cost or new_cost < cost[(n[0],n[1],ddir)]:
                entry_dir = entry[ddir]
                cost[(n[0],n[1],entry_dir)] =  new_cost
                Q.append((n[0],n[1],entry_dir))
    return out



# minus 1 for the last step
print(solve("l","T",depth = 9))

    