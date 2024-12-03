import re
import math

data = open('day03.txt').read()
t = 0
tt = 0

matches = re.findall(r'(?:mul)+\([1-9]\d*,[0-9]\d*\)',data)
for match in matches:
    t += math.prod(list(map(int,re.findall(r'\d+',match))))

matches = re.findall(r"mul\(\d*,\d*\)|do\(\)|don't\(\)",data)
flag = 1
for match in matches:
    if match == "do()":
        flag = 1
    elif match == "don't()":
        flag = 0
    else:
        if flag == 1:
            tt += math.prod(list(map(int,re.findall(r'\d+',match))))
print(t)
print(tt)
