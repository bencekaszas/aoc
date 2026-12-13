from collections import Counter
import math
counts = Counter([int(d) for d in open('2026/day01.txt').read().split('\n')])
print(math.prod([a for (a,_) in counts.most_common(3)]))
print(math.prod([a for (a,_) in counts.most_common()][-3:]))



