from collections import defaultdict

ranges,ids = open('2026/day05.txt').read().split('\n\n')

fresh = []

fresh2 = defaultdict(int)

for r in ranges.split('\n'):
    b,e = r.split('-')
    fresh.append((int(b),int(e)))
    
print(fresh)
count = 0
for i in ids.split('\n'):
    for interval in fresh:
        if interval[0] <= int(i) <= interval[1]:
            count += 1
            break   
        
count2 = 0 

union_intervals = []

for begin,end in sorted(fresh):
    if union_intervals and union_intervals[-1][1] >= begin - 1:
        union_intervals[-1][1] = max(union_intervals[-1][1], end)
    else:
        union_intervals.append([begin, end])

for b,e in union_intervals:
    count2 += e - b + 1


# print(union_intervals)
print(count, count2)