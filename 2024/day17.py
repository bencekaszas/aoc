import math
from tqdm import tqdm
A = 64
#2+(5+(8+(3+(2+(0+(4+(5+(6+(7 + (4+(6 +(4+ (0 +46*8)*8)*8)*8)*8)*8)*8)*8)*8)*8)*8)*8)*8)*8
#A = 202641903725098
B = 0
C = 0

input = [2,4,1,1,7,5,4,7,1,4,0,3,5,5,3,0]

out_str = []

def adv(x):
    print(x)
    global A
    tmp = A/pow(2,x)
    A = math.floor(tmp)
    
def bxl(x):
    print(x)
    global B
    tmp = B ^ x
    B = tmp
    
def bst(x):
    print(x)
    global B
    tmp = x % 8
    B = tmp

#3
def jnz():
    return A != 0
        
        
def bxc(x):
    
    global B
    tmp = B ^ C
    B = tmp
    
def out(x):
    print(x)
    tmp = x % 8
    print("OUT",tmp)
    out_str.append(tmp)

def bdv(x):
    print(x)
    global B
    tmp = A/pow(2,x)
    B = math.floor(tmp)

def cdv(x):
    print(x)
    global C
    tmp = A/pow(2,x)
    C = math.floor(tmp)
    
ops = [adv, bxl, bst, jnz, bxc, out, bdv, cdv]
combo = [True, False, True, False, False, True, True, True]
def run(input):
    n = len(input)
    pointer = 0
    while pointer < n-1:
        inp = input[pointer]
        operand = input[pointer+1]
        if inp != 3:
            op = ops[inp]
            print(op)
            if not combo[inp] or operand <=3:
                op(operand)
            else:
                if operand == 4:
                    op(A)
                elif operand == 5:
                    op(B)
                elif operand == 6:
                    op(C)
            pointer += 2 
        else:
            if jnz():
                pointer = operand
            else:
                pointer += 2
        print(A,B,C)




#for i in tqdm(range(10000000,1000000000)):
#    A = i
#    out_str = []
#    run(input)
#    if out_str == input:
#        print(i)
#        break
#run(input)
def find(program,ans):
    if program == []: return ans
    for t in range(8):
        a = ans << 3 | t
        b = a % 8
        b = b ^ 1
        c = a >> b
        b = b ^ c 
        b = b ^ 4
        if b % 8 == program[-1]:
            sub = find(program[:-1],a)
            if sub is None:
               continue
            return sub
            
print(find(input,0))
#run(input)
#print(out_str)
#print(input)
