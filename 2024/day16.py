from collections import defaultdict,deque
import tqdm
import time
dir = [(0,1),(-1,0),(0,-1),(1,0)]
dird = [[(-1,0),(1,0)],[(0,1),(0,-1)],[(-1,0),(1,0)],[(0,1),(0,-1)]]

LOWEST = 7036
#95444

class Node():

    def __init__(self, parent=None, position=None):
        self.parent = parent
        self.position = position

        self.g = 0
        self.h = 0
        self.f = 0
        self.dir = 0

    def __eq__(self, other):
        return self.position == other.position

grid = [list(x) for x in open('day16.in').read().strip().split('\n')]
rows = len(grid)
cols = len(grid[0]) 

print(grid)
#open = []
#closed = []
for i in range(rows):
    for j in range(cols):
        if grid[i][j] == 'S':
            S = (i,j)
        if grid[i][j] == 'E':
            E = (i,j)
        #if grid[i][j] == '.':
            #open.append((i,j))
        #if grid[i][j] == '#':
            #closed.append((i,j))
     
     
def A_star(S,E,grid):
    ans = []
    start = Node(None,S)
    end = Node(None,E)
    end.g = end.h = end.f = 0
    end.dir = None
    start.g = start.h = start.f = start.dir = 0
    open = [start]
    closed = defaultdict(int)
    while open:
        #print(len(open))
        current = open[0]
        current_index = 0
        for index, item in enumerate(open):
            if item.f < current.f:
                current = item
                current_index = index
        open.pop(current_index)
        closed[current.position] = current.f
        
        if current.f > LOWEST:
            continue
        
        print(current.position)
        print([x.position for x in open])
        #time.sleep(0.2)
        if current.position == end.position:
            path = []
            cur = current
            while cur is not None:
                path.append(cur.position)
                print(cur.position,cur.f)
                cur = cur.parent
                
            ans.append((current.f, path[::-1]))
        
            
        children = []
        
        c_d = current.dir
        dirs = [dir[c_d]] + dird[c_d] + [dir[(c_d + 2)%4]]
        #print(dirs)
        for d,i in zip(dirs,[0,1,1,2]):
            node_position = (current.position[0] + d[0], current.position[1] + d[1])
            #print("pot node",node_position ,d)
            if node_position[0] > (rows - 1) or node_position[0] < 0 or node_position[1] > (cols - 1) or node_position[1] < 0:
                continue
            if grid[node_position[0]][node_position[1]] == '#':
                continue
            
            child = Node(current, node_position)
            child.dir = dir.index(d)
            child.h = i * 1000
            children.append(child)
            #print([c.position for c in children])
        
        #if current.position == (3,11):
            #print("CHILDREN", [c.position for c in children])
        for child in children:
            dont = False

            child.g =  1
            child.f = current.f + child.g + child.h
            for clo in closed.keys():
                #print("Closed check: ",child.position,clo.position)
                if child.position == clo:
                    if closed[clo] < child.f:
                        dont = True
                    elif closed[clo] > child.f:
                        closed[clo] = child.f
                     
                    
                    break
            #for op in open:
            #    if child.f > op.f and child.position == op.position:
            #        #print("HERE", child.position,op.position)
            #        continue
                
            if not dont: open.append(child)
            
            #print([o.position for o in open])
    return ans

ans =A_star(S,E,grid)
print(ans)
print(path)
for r in range(rows):
    for c in range(cols):
        if (r,c) in path:
            print('X',end='')
        else:
            print(grid[r][c],end='')
    print()
print(ans[0][0])
print(len(path))