from functools import cache

data = [int(d) for d in open('day11.in').read().strip().split(' ')]

BLINKS = 75

@cache
def sim(stone, level):
    if level == BLINKS:
        return 1
    elif stone == 0:
        return sim(1,level+1)
    elif len(str(stone)) % 2 == 0:
        sstone = str(stone)
        return sim(int(sstone[:len(sstone) // 2]),level+1) + sim(int(sstone[len(sstone) // 2:]), level+1)
    else:
        return sim(stone * 2024, level + 1)

ans = 0
for stone in data:
    ans += sim(stone,0)
print(ans)