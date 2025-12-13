import itertools
from collections import defaultdict
from z3 import *



count = 0
count2 = 0
for line in open('2026/day10.txt').read().splitlines():
    line = line.split(' ')
    target, buttons, joltage = line[0], line[1:-1], line[-1]
    target = [1 if t == '#' else 0 for t in target[1:-1]]
    joltage = [int(x) for x in joltage[1:-1].split(',')]
    
    bs = []
    for b in buttons:
        b = [int(x) for x in b[1:-1].split(',')]
        bs.append(b)
    
    n = len(bs)
    
    looking = True
    i = 1
 
    while looking:
        for press in itertools.combinations_with_replacement(range(n),i):
            state = [0]*len(target)
            for p in list(press):
                b = bs[p]
                for j in b:
                    state[j] = (state[j] + 1) % 2
            
            if state == target:
                count += i
                looking = False
                break
        
        i += 1
    
    jol_to_button = defaultdict(list)
    for i,b in enumerate(bs):
        for j in b:
            jol_to_button[j].append(i)
    total = sum(joltage)
    s = Optimize()
    press = [Int(f'press_{i}') for i in range(n)]
    for p in press:
        s.add(p >= 0)
        s.add(p <= total)
    for j in range(len(joltage)):
        buttons_here = jol_to_button[j]
        s.add(Sum([press[b] for b in buttons_here]) == joltage[j])   
    s.minimize(Sum(press))
    
    if s.check() == sat:
        m = s.model()
        total_presses = sum([m[p].as_long() for p in press])
        count2 += total_presses
    

         
print(count, count2)       
                
        
    
    
    
    
    
    