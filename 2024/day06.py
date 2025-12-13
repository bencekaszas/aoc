import numpy as np

dir = {'U':(-1,0),'D':(1,0),'L':(0,-1),'R':(0,1)}
dd = ['U','R','D','L']
data = [[dd for dd in d] for d in open('day06.txt').read().strip().split('\n')]
data = np.pad(data,1,constant_values='0')
d2 = data.copy()
o_i,o_j = np.argwhere(data == '^')[0]
g_i,g_j = np.argwhere(data == '^')[0]


going = True
d = 'U'
steps = set()
while going:
    next = data[g_i + dir[d][0],g_j + dir[d][1]]
    if next == '0':
        data [g_i,g_j] = 'X'
        steps.add((g_i,g_j))
        going = False
    elif next == '#':
        d = dd[(dd.index(d) + 1) % 4]

    else:
        steps.add((g_i,g_j))
        data[g_i,g_j] = 'X'
        g_i += dir[d][0]
        g_j += dir[d][1]

print(np.sum(data == 'X'))
print(len(steps))

steps.remove((o_i,o_j))
ans = 0
ch = 0
for i,j in steps:
    board = data.copy()
    board[i,j] = '#'

    going = True
    d = 'U'
    g_i,g_j = o_i,o_j
    visited = set((g_i,g_j,d))
    while going:
        next = board[g_i + dir[d][0],g_j + dir[d][1]]
        if next == '0':
            break
        elif next == '#':
            visited.add((g_i,g_j,d))

            d = dd[(dd.index(d) + 1) % 4]

        else:
            
            visited.add((g_i,g_j,d))
            g_i += dir[d][0]
            g_j += dir[d][1]
            if (g_i,g_j,d) in visited:
                ans += 1
                break
    ch+= 1
    print(ch)
print(ans)
    