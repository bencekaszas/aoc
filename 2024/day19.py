from functools import cache
from tqdm import tqdm

ts,lines = open('day19.in').read().strip().split('\n\n')
ts = [t for t in ts.split(', ')]
all = 0
@cache
def check(line):
    c =0
    if line == '': return 1
    for t in ts:
        if len(t) > len(line): continue
        if t == line[:len(t)]:
            c += check(line[len(t):])
    
    return c

ans = 0
for line in tqdm(lines.splitlines()):
    ans += check(line)
print(ans)
