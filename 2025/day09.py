import bisect
import tqdm


data = [[int(x) for x in d.split(',')]for d in open('2026/day09.txt').read().split('\n')]
data_app = data + [data[0]]


green = set()

## green tiles
for i,d in enumerate(data):
    x1,y1 = d
    x2,y2 = data_app[i+1]
    if x1 == x2:
        if y2 > y1:
            for j in range(y1,y2+1):
                green.add((x1,j))
        else:
            for j in range(y2,y1+1):
                green.add((x1,j))
    else:
        if x2 > x1:
            for j in range(x1,x2+1):
                green.add((j,y1))
        else:
            for j in range(x2,x1+1):
                green.add((j,y1))       
    

#printing
import matplotlib.pyplot as plt
# xg = [x for (x,y) in green]
# yg = [y for (x,y) in green]
# plt.scatter(xg, yg, color='green', s=1)
# plt.savefig('2026/day09.png')



            
            
            
        



areas = []
for t1 in data:
    for t2 in data:
        areas.append((abs(t1[0] - t2[0]) + 1) * (abs(t1[1] - t2[1]) + 1))

print(sorted(areas)[-1])



