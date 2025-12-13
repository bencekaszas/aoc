from itertools import permutations
from collections import defaultdict

data = open('day21.in').read().strip().split('\n')

dirs = {'^':(-1,0), 'v':(1,0), '<':(0,-1), '>':(0,1)}

numpad = {'7':(0,0), '8':(0,1), '9':(0,2),
          '4':(1,0), '5':(1,1), '6':(1,2),
          '1':(2,0), '2':(2,1), '3':(2,2),
                     '0':(3,1), 'A':(3,2)}

dirpad = {           '^':(0,1), 'A':(0,2),
          '<':(1,0), 'v':(1,1), '>':(1,2)}

inv_dirpad = {v: k for k, v in dirpad.items()}
inv_dirs = {v: k for k, v in dirs.items()}

def dist(p1, p2):
    return p1[0] - p2[0], p1[1] - p2[1]

current_num = (3,2)
current_r1 = (0,2)
current_r2 = (0,2)

def get_shortest(obj,current, dir = True):
    dr, dc = dist(obj, current)
    print("dr, dc: ",dr, dc)
    ds = defaultdict(int)
    inst = []
    rs = []
    for i in range(abs(dr)):
        if dr < 0:
            rs.append('^')
        else:
            rs.append('v')
    cs =[]
    for i in range(abs(dc)):
        if dc < 0:
            cs.append('<')
        else:
            cs.append('>')
    inst = set(permutations(inst))
    if dir: 
        A = (0,2)
        zero = (0,0)
    else:
        A = (3,2)
        zero = (3,0)
    
    for i in inst:
        c = current
        cc = A
        for j in i:
            ds[i] += abs(dist(dirpad[j], cc)[0]) + abs(dist(dirpad[j], cc)[1])
            cc = dirpad[j]
            c = (c[0] + dirs[j][0], c[1] + dirs[j][1])
            if c == zero: ds[i] += 1000
        ds[i] += abs(dist(cc, A)[0]) + abs(dist(cc, A)[1])
    add = list(sorted(ds.items(), key=lambda kv: kv[1])[0][0]) + ['A']
    print(list(sorted(ds.items(), key=lambda kv: kv[1])))
    return ''.join(add)

            
    
def move(current, line, dir = True):
    add = []
    for char in line:
        if dir: obj = dirpad[char]
        else: obj = numpad[char]
        add.append(get_shortest(obj,current))
        current = obj

       
    return ''.join(add)

anss = 0
for line in data:
    numpart = int(line[:-1])

    rob1 = move(current_num, line, False)

    print(rob1)

    rob2 = move(current_r1, rob1)
    print(rob2)
    

       
    ans = move(current_r2, rob2)
    print(ans)
    print(len(ans)) 
    print(numpart)  
    anss += len(ans) * numpart

print(anss)
        
        