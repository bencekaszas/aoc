from collections import defaultdict
import functools

points = defaultdict(list)
for line in open('2026/day11.txt').read().split('\n'):
    point, conns = line.split(':')
    conns = conns.strip().split(' ')
    points[point] = conns


@functools.cache
def numPaths(node1, node2):
    if (node1 == node2): 
        return 1

    totalPaths = 0
    for nextNode in points[node1]:
        totalPaths += numPaths(nextNode, node2)

    return totalPaths

print(numPaths('you', 'out'))
print(numPaths('svr', 'fft') * numPaths('fft', 'dac') * numPaths('dac', 'out'))

