from itertools import product
import numpy as np
data = [d.split(":") for d in open('day07.txt').read().strip().split('\n')]

for d in data:
    d[0] = int(d[0])
    d[1] = list(map(int,d[1].split(" ")[1:]))

add = lambda x,y: x + y
mul = lambda x,y: x * y
conc = lambda x,y: int(str(x) + str(y))

def solve(nums,target,p2 = True):
    ops = [add,mul]
    if p2:
        ops.append(conc)
    for op in product(ops, repeat=len(nums)-1):
        total = nums[0]
        for o,val in zip(op,nums[1:]):
            total = o(total,val)

        if total == target:
            return True
    
    return False


ans = 0
for target,nums in data:
    if solve(nums,target):
        ans += target
            
print(ans)