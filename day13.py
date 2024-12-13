import numpy as np

data = [d for d in open('day13.in').read().strip().split('\n\n')]

ans = 0
for d in data:
    d = d.split('\n')
    x1 = int(d[0].split('+')[1].split(',')[0])
    y1 = int(d[0].split('+')[2])
    x2 = int(d[1].split('+')[1].split(',')[0])
    y2 = int(d[1].split('+')[2])
    b1 = int(d[2].split('=')[1].split(',')[0])
    b2 = int(d[2].split('=')[2])
    A = [[x1,x2],[y1,y2]]
    b = [b1 +10000000000000,b2 + 10000000000000]
    det = A[0][0]*A[1][1] - A[0][1]*A[1][0]
    print(det)
    A_inv = np.array([[A[1][1],-A[0][1]],[-A[1][0],A[0][0]]])
    
    
    c = [3,1]
    print(A,b)
    print(A_inv)
    print(b,det)
    X = A_inv @ b 
    print(X)
    if X[0] % det == 0 and  X[1] % det == 0: 
        ans += 3*int((X[0]/det)) + int((X[1]/det))
    print(ans)
    
print(ans)
