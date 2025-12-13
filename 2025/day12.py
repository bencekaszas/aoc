data = open('2026/day12.txt').read().split('\n\n')
shapes,rows = data[:-1], data[-1].split('\n')

def shapetoCoord(shape):
    coords = []
    for i,s in enumerate(shape):
        coords += [(i,j)for j,ch in enumerate(s) if ch == '#']
    return coords
polyominos = {}
for i, shape in enumerate(shapes):
    shape = shape.split(':')[1].strip().split()
    polyominos[i] = shapetoCoord(shape)


c = 0
for row in rows:
    shapeList = [int(d) for d in row.split(':')[1].split()]
    box = row.split(':')[0].strip().split('x')
    box = (int(box[0]), int(box[1]))
    #print(shapeList)
    #print([len(polyominos[i])*s for i,s in enumerate(shapeList)])
    #print(box[0]*box[1])
    if sum([len(polyominos[i])*s for i,s in enumerate(shapeList)]) > box[0]*box[1]:
        print("NO")
        c += 1
        continue
    
print(c)
print(len(rows)-c)