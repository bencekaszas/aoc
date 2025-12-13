data = [[int(dd) for dd in d] for d in open('2026/day03.txt').read().split('\n')]


def sol(p2=False):
    
    l = 1
    if p2: l = 11
    
    first = sorted(d[:-l],reverse=True)[0]
    idx = d.index(first)+1
    j = [str(first)]
    
    if p2:
        for i in range(1,11):
            next = sorted(d[idx:-(11-i)],reverse=True)[0]
            j.append(str(next))
            idx = d[idx:].index(next) + idx +1
    
    next = sorted(d[idx:],reverse=True)[0]
    j.append(str(next))
    
    return int(''.join(j))


c = 0
cc = 0
for d in data: 
    c += sol()
    cc += sol(p2 = True)


print(c,cc)