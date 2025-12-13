from collections import defaultdict,deque
import tqdm

dir = {'^':(-1,0),'v':(1,0),'<':(0,-1),'>':(0,1)}


grid,moves = open('day15.in').read().strip().split('\n\n')
grid  = [list(x) for x in grid.split('\n')]
moves = "".join(moves.split('\n'))
rows = len(grid)
cols = len(grid[0])

points = {}
for r in range(rows):
    for c in range(cols):
        points[(r,c)] = grid[r][c]

def move(m):
    r,c =list(points.keys())[list(points.values()).index('@')]
    dr,dc = dir[m]
    
    stack = deque([(r,c)])
    nr = r + dr
    nc = c + dc
    while True:
        if points[(nr,nc)] == '#':
            return
        elif points[(nr,nc)] == 'O':
            stack.appendleft((nr,nc))
            #print("found O",stack)
            nr = nr + dr
            nc = nc + dc
            continue
        elif points[(nr,nc)] == '.':
            os = list(stack)[:-1]
            #print(stack)
            for sr,sc in os:
                points[(sr,sc)] = '.'
                points[(sr+dr,sc+dc)] = 'O'
            
            ar,ac = list(stack)[-1]
            points[(ar,ac)] = '.'
            points[(ar+dr,ac+dc)] = '@'
            return
     
     
print(points) 
for m in tqdm.tqdm(moves):
    move(m)

#    for r in range(rows):
#        for c in range(cols):
#            print(points[(r,c)],end='')
#        print()
#print(points)
#print(moves)

ans = 0
for r,c in list(points.keys()):
    if points[(r,c)] == 'O':
        ans+= 100*r + c
print(ans)