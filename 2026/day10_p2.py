from collections import defaultdict
import queue
import heapq
from math import prod

dirs = {(-1,0):"U",(0,-1):"L",(1,0):"D",(0,1):"R"}

def heuristic(a, b):
    (x1, y1) = a
    (x2, y2) = b
    return abs(x1 - x2) + abs(y1 - y2)

def neigh(p,path):
    x,y = p
    n=[]
    for d in [-1,1]:
        if (x,y+d) in path:
            n.append((x,y+d))
        if (x+d,y) in path:
            n.append((x+d,y))
    return n

def pboard(current,height,width):
    for h in range(height):
        l = []
        for w in range(width):
            if (h,w) in list(current):
                l.append("X")
            else:
                l.append(coords[(h,w)])
        print("".join(l))
    print()


grids = open('2026/day10.txt').read().split("\n\n")


tot = []
for grid in grids:
    data = grid.splitlines()


    coords = defaultdict()
    revcoords = defaultdict(list)
    height = len(data)
    width = len(data[0])
    for h in range(height):
        for w in range(width):
            coords[(h,w)] = data[h][w]
            revcoords[data[h][w]].append((h,w))


    robots,shelters,path = revcoords["@"],revcoords["S"],revcoords["."]+revcoords["S"] + revcoords["@"]

    # costs = defaultdict()
    # for start,end in zip(shelters,robots):
    #     Q = queue.PriorityQueue()
    #     Q.put(start,0)

    #     came_from = dict()
    #     cost_so_far = defaultdict(int)
    #     came_from[start] = None
    #     cost_so_far[start] = 0

    #     while not Q.empty():
    #         current = Q.get()
    #         print(current,coords[current])

    #         if current == end:
    #             #cost += cost_so_far[current]
    #             break
                
    #         for next in neigh(current,path):
    #             new_cost = cost_so_far[current] + 1
    #             if next not in cost_so_far or new_cost < cost_so_far[next]:
    #                 cost_so_far[next] = new_cost
    #                 priority = new_cost
    #                 Q.put(next,priority)
    #                 came_from[next] = current
    #     costs[end] = (cost_so_far.copy())



    # print("costs",costs)


    cost = 0


    start = tuple(robots)

    # Q = queue.PriorityQueue()
    # Q.put(robots,[0 for r in robots])
    Q = []
    heapq.heappush(Q,(0,robots))

    cost_so_far = defaultdict()
    cost_so_far[start] = 0

    while Q:
        _,current = heapq.heappop(Q)
        current = tuple(current)

        if all([c == end for c,end in zip(current,shelters)]):
            tot.append(cost_so_far[current])
            print(tot)
            break

        for d in [(-1,0),(0,-1),(1,0),(0,1)]:
            dx,dy = d
            next = []
            for c in current:
                x,y = c
                if (x+dx,y+dy) in path:
                    next.append((x+dx,y+dy))
                else:
                    next.append(c)
            next = tuple(next)
            new_cost = cost_so_far[current] + 1
            if next not in cost_so_far or new_cost < cost_so_far[next]:
                cost_so_far[next] = new_cost
                priority = new_cost + max([heuristic(end,n) for end,n in zip(shelters,next)])
                #max([costs[r][n] for r,n in zip(robots,next)])
                #max([heuristic(end,n) for end,n in zip(shelters,next)])
                heapq.heappush(Q,(priority,next))       

print(prod(tot))


