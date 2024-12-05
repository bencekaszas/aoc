from collections import defaultdict

dict = defaultdict(list)

rules,data = [d.split("\n") for d in open('day05.txt').read().strip().split('\n\n')]

rules = [tuple(map(int,r.split("|"))) for r in rules]

for (a,b) in rules:
    dict[a].append(b)


def check_val(val,ind,line):
    for v in dict[val]:
        if v in line[:ind]:
            return False

    return True

good = []
bad = []
bad2 = []
for line in data:
    line = list(map(int,line.split(',')))
    t = 0
    for i,l in enumerate(line):
        if l in dict:
            if not check_val(l,i,line):
                t += 1
            
    if t == 0:
        good.append(line)
    else: 
        bad2.append(t)
        bad.append(line)
        
ans = 0
for g in good:
    ans += g[len(g)//2]
print(ans)


def check_val_2(val,ind,line):
    for v in dict[val]:
        if v in line[:ind]:
            return (False,v, line[:ind].index(v))

    return (True,0,0)

class StopLookingForThings(Exception): pass

def recount(line):
    t = 0
    for i,l in enumerate(line):
        if l in dict:
            if not check_val(l,i,line):
                t += 1
    return t

while sum(bad2) > 0:
    try:
        for i,line in enumerate(bad):
            o = 0
            for j,l in enumerate(line):
                if l in dict:
                    ch,valu,idx = check_val_2(l,j,line)
                    if not ch:
                        line[j] = valu
                        line[idx] = l

                        bad2[i] = recount(line)
                        raise StopLookingForThings()
    except StopLookingForThings:
        pass
ans2 = 0
for b in bad:
    ans2 += b[len(b)//2]
print(ans2)



