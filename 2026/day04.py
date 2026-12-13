
def match(pattern,repeat,index):
    full = repeat*100

    for k in range(len(pattern)-index):
        if pattern[index+k] == '?':
            continue
        elif full[k] == '?':
            new = list(repeat)
            new[k % len(repeat)] = pattern[index+k]
            new = ''.join(new)
            full = new*100
        else:
            if pattern[index+k] == full[k]:
                continue
            else:
                return False
    return True

def check(d):
    i = 0 
    while(d[i] == "?" and i < len(d)-1): 
        i+=1
    if i == len(d) - 1:
        return 1

    j = i
    while j < len(d):
        if match(d,d[i:j+1],i):
            return j-i+1
        else:
            j+=1
    if j == len(d)+1:
        return len(d)-1


data = open('2026/day04.txt').read().split('\n')

 
print(sum([check(d) for d in data]))

d = "".join(data)
print(check(d))



