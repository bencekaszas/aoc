data = [d.split() for d in open('2026/day06.txt').read().split('\n')]
nums, ops = [[int(dd) for dd in d] for d in data[:-1]],data[-1]
  
c = 0  
for i in range(len(ops)):
    if ops[i] == '*':
        t = 1
        for n in nums:
            t *= n[i]
    else:
        t = 0
        for n in nums:
            t += n[i]
     
    c += t   

print(c)


data = open('2026/day06.txt').read().splitlines()


data_col = []
op = ' '
for i in range(len(data[0])):
    col = []

    for j,d in enumerate(data):
        if j < len(data) - 1:
            col.append(d[i])
        else:
            if d[i] != ' ':
                op = d[i]
            
            if col == [' '] * j:
                col.append(d[i])
            else:
                col.append(op)
    data_col.append(col)

data_col.append([' '] * len(data_col[0]))
cc = 0
t = 1
for nc,col in enumerate(data_col):
    if col[-1] != ' ':
        num,op = int(''.join(col[:-1])), col[-1]
        if op == '*':
            t *= num
        else:
            t += num
    
    
    else:
        if data_col[nc-1][-1] == '+':
            cc += t - 1
        else:
            cc += t
        t = 1        

print(cc)

