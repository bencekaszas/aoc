import re
from itertools import product
from functools import reduce


def push(display, button):
    val = display
    if re.match("\[\d\]",button):
        val = int(str(display) + button[1])
    elif re.match("\[\*\d\]",button):
        val = display * int(button[2])
    elif re.match("\[/\d\]",button):
        val = display // int(button[2])
    elif re.match("\[\d->\d\]",button):
        val = int(str(display).replace(button[1],button[4]))
    elif button == "[oct]":
        val = int(oct(display)[2:])
    elif button == "[bksp]":
        if display< 10:
            return 0
        val = int(str(display)[:-1])

    if val < 10000:
        return val
    else:
        return display



data = open('2026/day05.txt').read().split()



vs = set()
for b in list(product(data,repeat=3)):
    vs.add(reduce(push,b,0))
print(sum(list(vs)))


found = False
vs = set([0])
al = set()
while not found:
    vvs = set()
    for v in vs:
        for b in data:
            vvs.add(push(v,b))    
    
    if len(list(al.union(vvs))) == len(list(al)):
        found = True
    
    vs = vvs
    al = al.union(vvs)

print(sum(list(al)))