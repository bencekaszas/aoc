import numpy as np

data = [['.'] + [dd for dd in d] + ['.'] for d in open('2026/day04.txt').read().split('\n')]





width = len(data[0]) - 2 
height = len(data)



padded_data  = [['.'] * (width+2)] + data + [['.'] * (width+2)]

adj = [(-1,0),(-1,-1),(0,-1),(1,-1),(1,0),(1,1),(0,1),(-1,1)]

total = 0

def step():
    cc = 0
    rem = []
    for h in range(1,height + 1):
        for w in range(1,width + 1):
            if padded_data[h][w] == '@':
                c = 0
                #print(w,h, padded_data[h])
                for dx,dy in adj:
                    
                    nw = w + dx
                    nh = h + dy
                    #print(nw,nh,padded_data[nh][nw])
                    if padded_data[nh][nw] == '@': 
                        c += 1
                    
            
                if c < 4: 
                    cc += 1
                    rem.append((w,h))
    
    for w,h in rem:
        padded_data[h][w] = '.'
    
    return cc
              
cc = 1
while cc != 0:
    cc = step()
    #print(cc)
    total += cc

print(total)