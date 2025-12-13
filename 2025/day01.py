data = [(d[0],int(d[1:])) for d in open('2026/day01.txt').read().split('\n')]

print(data)

c = 50
cc = 0
ccc = 0
for d in data:
    
    if d[0] == 'L':
        #c -= d[1]
        
        for i in range(d[1]):
            c -= 1
            #print(c)
            if c == 0:cc += 1
            if c < 0:
                c = 99


    elif d[0] == 'R':
        for i in range(d[1]):
            c += 1
            #print(c)
            if c == 100: 
                cc += 1
                c = 0

print(cc)
print( 71 // 100)    

    