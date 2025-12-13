data = [(int(d.split('   ')[0]),int(d.split('   ')[1])) for d in open('day01.txt').read().split('\n')[:-1]]

f,s = [],[]
for i in range(len(data)):
    f.append(data[i][0])
    s.append(data[i][1])

f.sort()
s.sort()

t = 0
sim = 0
for i in range(len(data)):
    t += abs(f[i] - s[i])
    sim += s.count(f[i]) * f[i]

print(t)
print(sim)
