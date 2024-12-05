import numpy as np
import re

data = [[dd for dd in d] for d in open('day04.txt').read().strip().split('\n')]
a = len(data)
diags = [np.diag(data, k=i).tolist() for i in range(-a+1,a)]
diags2 = [np.diag(np.flipud(data), k=i).tolist() for i in range(-a+1,a)]
data2 = [d for d in np.transpose(data)]
t = 0
for line in data + data2 + diags + diags2:
    l = ''.join(line)
    ll = ''.join(np.flip(line))
    t += len(re.findall("XMAS",l)) + len(re.findall("XMAS",ll))
    
print(t)

def check_cross(mat):
    fl = np.flipud(mat)
    if "".join(np.diag(mat)) == "MAS" or "".join(np.diag(mat)) == "SAM":
        if "".join(np.diag(fl)) == "MAS" or "".join(np.diag(fl)) == "SAM":
            print(mat)
            return 1

    return 0 
tt = 0
paddata = np.pad(data,1,constant_values='X')
for i,line in enumerate(paddata[1:-1]):
    for j,c in enumerate(line[1:-1]):
        if c == 'A':
            tt += check_cross(paddata[i:i+3,j:j+3])
print(tt)