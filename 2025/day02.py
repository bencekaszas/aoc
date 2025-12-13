data = [(int(d.split('-')[0]),int(d.split('-')[1])) for d in open('2026/day02.txt').read().split(',')]

def seq_rep_at_least_twice(str):
    seq_len = len(str)
    
    for i in range(1,seq_len):
        substring = str[0:i]
        #print(str.count(substring))
        if str.count(substring) *len(substring) == seq_len:
            return int(str)
    return 0
    
c = 0
cc = 0
for d in data:
    #print(d)
    for i in range(d[0], d[1]+1):
        str_i = str(i)
        if str_i[:len(str_i)//2] == str_i[len(str_i)//2:]:
            c += i
        cc += seq_rep_at_least_twice(str_i)
            
print(c,cc)
