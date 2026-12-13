import math

seed, start, end = [d.split(" ")[-1] for d in open('2026/day08.txt').read().splitlines()]
start = int(start)
end = int(end)
l = len(seed)


for offset in [0,100000000000000]:
    out=[]
    for n in range(start+offset,start+end+offset):
        k = math.floor(1/2 * (math.sqrt(-8*l+8*n+1)+1))
        if k == 1/2 * (math.sqrt(-8*l+8*n+1)+1):
            k -=1
        while k > 0:
            n = l + ((k-1)*k)/2 + 2*k - n
            try:
                k = math.floor(1/2 * (math.sqrt(-8*l+8*n+1)+1))
                if k == 1/2 * (math.sqrt(-8*l+8*n+1)+1):
                    k-=1
            except ValueError:
                out.append(seed[int(n)-1])
                break
        else:
            out.append(seed[int(n)-1])
    print("".join(out))