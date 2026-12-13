from collections import defaultdict
import queue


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


grids = open('2026/day10.txt').read().split("\n\n")


tot = 1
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

    robots,shelters,path = revcoords["@"],revcoords["S"],revcoords["."]+revcoords["S"]


    cost = 0
    for start,end in zip(robots,shelters):
        Q = queue.PriorityQueue()
        Q.put(start,0)

        came_from = dict()
        cost_so_far = dict()
        came_from[start] = None
        cost_so_far[start] = 0

        while not Q.empty():
            current = Q.get()
            print(current,coords[current])

            if current == end:
                cost += cost_so_far[current]
                break
                
            for next in neigh(current,path):
                new_cost = cost_so_far[current] + 1
                if next not in cost_so_far or new_cost < cost_so_far[next]:
                    cost_so_far[next] = new_cost
                    priority = new_cost + heuristic(end,next)
                    Q.put(next,priority)
                    came_from[next] = current
    tot *= cost
print(tot)




