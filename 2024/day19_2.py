from functools import cache


ts,lines = open('day19.in').read().strip().split('\n\n')
ts = [t for t in ts.split(', ')]
all = 0
@cache
def check(line):
    global all
    if line == '':
        all += 1
        return True
    for t in ts:
        if len(t) > len(line): continue
        if t == line[:len(t)]:
            if check(line[len(t):]):
                #yield True
                continue
    
    return False

ans = 0
for line in lines.splitlines():
    if check(line):
        ans += 1
print(ans)
print(all)