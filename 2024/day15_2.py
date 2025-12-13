from collections import defaultdict,deque
import tqdm
import time
dir = {'^':(-1,0),'v':(1,0),'<':(0,-1),'>':(0,1)}


grid,moves = open('day15.in').read().strip().split('\n\n')
grid  = [list(x) for x in grid.split('\n')]
moves = "".join(moves.split('\n'))
rows = len(grid)
cols = len(grid[0]) * 2


points = {}
for r in range(rows):
    offset = 0
    for c in range(cols): 
        if grid[r][c//2] == 'O':
            if c %2 == 0:
                points[(r,c)] = '['
            else:
                points[(r,c)] = ']'
        elif grid[r][c//2] == '@':
            if c %2 == 0:
                points[(r,c)] = '@'
            else:
                points[(r,c)] = '.'
        else:
            points[(r,c)] = grid[r][c//2]
        
for r in range(rows):
    for c in range(cols):
        print(points[(r,c)],end='')
    print()     


def move(m):
    r,c =list(points.keys())[list(points.values()).index('@')]
    dr,dc = dir[m]
    
    stack = deque([(r,c)])
    nr = r + dr
    nc = c + dc
    
    check = [(nr,nc)]
    while True:
        if any([points[c] == '#' for c in check]):
            return
        elif any([points[c] == ']' or points[c] == '[' for c in check]):
            newcheck = []
            print([points[c] for c in check])
            if any([points[c] == ']' for c in check]):
                print("found ]")
                for (parr,parc) in [c for c in check if points[c] == ']']:
                    if m == '^' or m == 'v':
                        stack.appendleft((parr,parc))
                        if (parr,parc-1) not in check:
                            stack.appendleft((parr,parc-1))
                            newcheck.append((parr + dr,parc + dc - 1))
                        newcheck.append((parr + dr,parc + dc))
                        
            
                    elif m == '<':
                        stack.appendleft((parr,parc))
                        stack.appendleft((parr,parc-1))
                        newcheck.append((parr + dr,parc + dc - 1))
                    else:
                        print("error")
                        time.sleep(100)
            if any([points[c] == '[' for c in check]):
                print("found [")
                for (parr,parc) in [c for c in check if points[c] == '[']:
                    if m == '^' or m == 'v':
                        stack.appendleft((parr,parc))
                        if (parr,parc+1) not in check:
                            stack.appendleft((parr,parc+1))
                            newcheck.append((parr + dr,parc + dc + 1))
                        newcheck.append((parr + dr,parc + dc))
                        
            
                    elif m == '>':
                        stack.appendleft((parr,parc))
                        stack.appendleft((parr,parc+1))
                        newcheck.append((parr + dr,parc + dc + 1))
                    else:
                        print("error")
                        time.sleep(100)
            check = newcheck         
            continue
            
        elif all([points[c] == '.' for c in check]):
            os = list(stack)[:-1]
            for sr,sc in os:
                print(points[(sr,sc)])
                points[(sr+dr,sc+dc)] = points[(sr,sc)]    
                points[(sr,sc)] = '.'
                
            
            ar,ac = list(stack)[-1]
            points[(ar,ac)] = '.'
            points[(ar+dr,ac+dc)] = '@'
            return
        else:
            print("error")
            time.sleep(100)
     
     
#print(points) 
for m in moves:
    move(m)

#    for r in range(rows):
#        for c in range(cols):
#            print(points[(r,c)],end='')
#        print()
#print(points)
#print(moves)

ans = 0
for r,c in list(points.keys()):
    if points[(r,c)] == '[':
        ans+= 100*r + c
print(ans)