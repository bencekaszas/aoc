from itertools import permutations
from collections import defaultdict

data = open('day21.in').read().strip().split('\n')

dirs = {'^':(-1,0), 'v':(1,0), '<':(0,-1), '>':(0,1)}

numpad = {'7':(0,0), '8':(0,1), '9':(0,2),
          '4':(1,0), '5':(1,1), '6':(1,2),
          '1':(2,0), '2':(2,1), '3':(2,2),
                     '0':(3,1), 'A':(3,2)}

dirpad = {           '^':(0,1), 'A':(0,2),
          '<':(1,0), 'v':(1,1), '>':(1,2)}

inv_dirpad = {v: k for k, v in dirpad.items()}
inv_dirs = {v: k for k, v in dirs.items()}



for line in data:
    numpart = int(line[:-1])
    l = 'A' + line
    for i in range(len(l)-1):
        print(l[i]+ l[i+1])