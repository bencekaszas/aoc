import matplotlib.pyplot as plt
import tqdm
import bisect

data = [[int(x) for x in d.split(',')]for d in open('2026/day09.txt').read().split('\n')]


xs = sorted(list(set([x for (x,y) in data])))
ys = sorted(list(set([y for (x,y) in data])))

xg = [xs.index(x) for (x,y) in data]
yg = [ys.index(y) for (x,y) in data]

# plt.plot(xg, yg, color='green',linestyle='-', linewidth=1)
# plt.savefig('2026/day09-rankcompressed.png')

data_rankcompressed = [(xs.index(x), ys.index(y)) for (x,y) in data]
data_rc_app = data_rankcompressed + [data_rankcompressed[0]]
green = set()

## green tiles
for i,d in enumerate(data_rankcompressed):
    x1,y1 = d
    x2,y2 = data_rc_app[i+1]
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
    
#print(green)
gmax = (max([x[0] for x in green]), max([x[1] for x in green]))
gmin = (min([x[0] for x in green]), min([x[1] for x in green]))


#print(gmax, gmin)
from functools import lru_cache as memo
@memo
def get_col(x):
    return [y for (xx,y) in green if xx == x]
@memo
def get_row(y):
    return [x for (x,yy) in green if yy == y]




for x in tqdm.tqdm(range(gmin[0], gmax[0]+1)):
    for y in range(gmin[1], gmax[1]+1):
        if (x,y) not in green:
            col = get_col(x)
            row = get_row(y)
            col_add = False
            row_add = False
            
            if len(col) >= 2:
                col = sorted(col)
                if y > col[0] and y < col[-1]:
                    col_add = True
            if len(row) >= 2:
                row = sorted(row)
                if x > row[0] and x < row[-1]:
                    row_add = True
            if col_add and row_add:
                #print("Filling in", (x,y))
                green.add((x,y))

xg = [x for (x,y) in green]
yg = [y for (x,y) in green]
# high res pixel image
plt.imshow
plt.imshow([[1 if (x,y) in green else 0 for x in range(gmin[0], gmax[0]+1)] for y in range(gmin[1], gmax[1]+1)], cmap='Greens', origin='lower')
plt.savefig('2026/day09-rc-filled.png')


areas = []
for t1 in tqdm.tqdm(data_rankcompressed):
    for t2 in data_rankcompressed:
        if t1 != t2:
            inside = True
            xmin = min(t1[0], t2[0])
            xmax = max(t1[0], t2[0])
            ymin = min(t1[1], t2[1])
            ymax = max(t1[1], t2[1])
            #print(t1, t2, xmin, xmax, ymin, ymax)
            for x in range(xmin, xmax+1):
                for y in range(ymin, ymax+1):
                    #print((x,y))
                    if (x,y) not in green:
                        inside = False
                        break
                else:
                    continue
                break
            
            if inside:
                # real coords
                xmin_real = xs[xmin]
                xmax_real = xs[xmax]
                ymin_real = ys[ymin]
                ymax_real = ys[ymax]
                areas.append((xmax_real - xmin_real + 1) * (ymax_real - ymin_real + 1))

print(sorted(areas)[-1])




