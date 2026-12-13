import re
from collections import defaultdict
from z3 import *

vs = defaultdict(tuple)
s = Solver()

for d in open('2026/day07.txt').read().splitlines():
    c = d.split(" ")[0]
    vs[c] = (Real(c + "x"),Real(c + "y"))

    if re.search("is at",d): 
        _,x,y = d.replace(" is at ",",").split(',')

        s.add(vs[c][0] == int(x))
        s.add(vs[c][1] == int(y))
    if re.search("from",d):
        _,x1,y1,c1 = d.replace(" is ",",").replace(" from ",",").split(',')
        if c1 not in vs:
            vs[c1] = (Real(c1 + "x"),Real(c1 + "y"))            
        s.add(vs[c1][0] + int(x1) == vs[c][0])
        s.add(vs[c1][1] + int(y1) == vs[c][1])

    if re.search("between",d):
        _,c1,c2 = d.replace(" is between ",",").replace(" and ",",").split(',')
        if c1 not in vs:
            vs[c1] = (Real(c1 + "x"),Real(c1 + "y"))
        if c2 not in vs:
            vs[c2] = (Real(c2 + "x"),Real(c2 + "y"))

        s.add(vs[c1][0] + vs[c2][0] == (vs[c][0])*2)
        s.add(vs[c1][1] + vs[c2][1] == (vs[c][1])*2)

s.check()
m = s.model()
for c in ["SHOVEL","X"]:
    print(m[vs[c][0]],m[vs[c][1]])






