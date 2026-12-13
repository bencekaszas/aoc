from collections import  Counter


def cyc(elem):
    start = "vbgyor"
    ind = start.index(elem)
    return start[ind:] + start[:ind]


data =[d for d in open('2026/day02.txt').read()]
counts = Counter(data)
inp = "roygbv"



## part 1
step = 0
for d in data:
    step +=1
    while inp[step % 6] != d:
        step += 1

print(step)


## part 2   

curr = 'r'
step = 0
for i in range(len(data)):
    candidates = cyc(curr)
    for c in candidates:
        if counts[c] > 0:
            curr = c
            counts[c] -= 1
            break
    
    step +=1
    while inp[step % 6] != curr:
            step += 1

print(step)

