from collections import defaultdict,deque
import queue


l_in = ["-","F","L"]
u_in = ["F","7","|"]
r_in = ["-","7","J"]
d_in = ["|","L","J"] 


l_block = ["#","7","J","|"]
u_block = ["#","L","J","-"]
r_block = ["#","L","F","|"]
d_block = ["#","F","7","-"]


data = open('2026/day09.txt').read().splitlines()
cs = defaultdict()
ncs = 0
neigh = defaultdict(list)
height = len(data)
width = len(data[0])
dirs = [-1,1]
membership = defaultdict()
dotmem = defaultdict(set)

def update_trace():
    traces = []
    seen = set()
    for c in cs:
        if c in seen or cs[c] == "#" or cs[c] == ".":
            continue
        ppos = c
        match cs[c]:
            case "-":
                pos1 = (c[0]+1,c[1])
                pos2 = (c[0]-1,c[1])
            case "F":
                pos1 = (c[0]+1,c[1])
                pos2 = (c[0],c[1]+1)
            case "L":
                pos1 = (c[0]+1,c[1])
                pos2 = (c[0],c[1]-1)
            case "J":
                pos1 = (c[0]-1,c[1])
                pos2 = (c[0],c[1]-1)
            case "7":
                pos1 = (c[0]-1,c[1])
                pos2 = (c[0],c[1]+1)
            case "|":
                pos1 = (c[0],c[1]-1)
                pos2 = (c[0],c[1]+1)
        trace = set([c])
        Q = deque([(pos1,ppos),(pos2,ppos)])
        while Q:
            pos,ppos = Q.popleft()
            if pos in trace or cs[pos] == "#" or cs[pos] == ".":
                continue
            x,y = pos
            x2,y2 = ppos
            trace.add(pos)
            match cs[pos]:
                case "|":
                    if y-y2 > 0:  
                        pos = (x,y+1)
                    else:
                        pos = (x,y-1)
                case "-": 
                    if x-x2 > 0:  
                        pos = (x+1,y)
                    else:
                        pos = (x-1,y)
                case "F": 
                    if y-y2 < 0:  
                        pos = (x+1,y)
                    else:
                        pos = (x,y+1)            
                case "7": 
                    if y-y2 < 0:  
                        pos = (x-1,y)
                    else:
                        pos = (x,y+1)
                case "L": 
                    if y-y2 > 0:  
                        pos = (x+1,y)
                    else:
                        pos = (x,y-1)            
                case "J": 
                    if y-y2 > 0:  
                        pos = (x-1,y)
                    else:
                        pos = (x,y-1)        
            ppos = (x,y)
            Q.append((pos,ppos))
        seen |= trace
        traces.append(trace)


    for i,t in enumerate(traces):
        for c in t:
            membership[c] = i
    for c in cs:
        x,y = c
        if cs[c] == ".":
            n = (x-1,y)
            if n in cs and cs[n] in l_in:
                if c in dotmem:
                    dotmem.pop(c)
                dotmem[c].add(membership[n])
            n = (x+1,y)
            if n in cs and cs[n] in r_in:
                if c in dotmem:
                    dotmem.pop(c)
                dotmem[c].add(membership[n])
            n = (x,y-1)
            if n in cs and cs[n] in u_in:
                if c in dotmem:
                    dotmem.pop(c)
                dotmem[c].add(membership[n])
            n = (x,y+1)
            if n in cs and cs[n] in d_in:
                if c in dotmem:
                    dotmem.pop(c)
                dotmem[c].add(membership[n])
def contains_loop():
    ppos = (0,0)
    pos = (1,0)
    seen = set((0,0))
    while pos not in seen:
        x,y = pos
        x2,y2 = ppos
        seen.add(pos)
        match cs[pos]:
            case "|":
                if y-y2 > 0:  
                    pos = (x,y+1)
                else:
                    pos = (x,y-1)
            case "-": 
                if x-x2 > 0:  
                    pos = (x+1,y)
                else:
                    pos = (x-1,y)
            case "F": 
                if y-y2 < 0:  
                    pos = (x+1,y)
                else:
                    pos = (x,y+1)            
            case "7": 
                if y-y2 < 0:  
                    pos = (x-1,y)
                else:
                    pos = (x,y+1)
            case "L": 
                if y-y2 > 0:  
                    pos = (x+1,y)
                else:
                    pos = (x,y-1)            
            case "J": 
                if y-y2 > 0:  
                    pos = (x-1,y)
                else:
                    pos = (x,y-1)        
        ppos = (x,y)

    return len(seen)+ 1 == ncs
def pboard(coords):
    for h in range(height):
        l = []
        for w in range(width):
            #l.append(coords[w,h])
            if (w,h) in membership:
                cl = str(membership[(w,h)])
                if len(cl) > 1:
                    cl = cl[1]
                l.append(cl)
            else:
                l.append(coords[w,h])
        print("".join(l))
    print()
def possible(x,y,coords):
    n = []
    for dx in dirs:
        if (x+dx,y) in coords:
            n.append(coords[(x+dx,y)])
        else:
            n.append('#')
        if (x,y+dx) in coords:
            n.append(coords[(x,y+dx)])            
        else:
            n.append('#')

    l,u,r,d = n
    p = set()
    if r in r_in + ["."] and d in d_in + ["."] and l not in l_in and u not in u_in:
        p.add("F")   
    if l in l_in + ["."] and d in d_in + ["."] and u not in u_in and r not in r_in:
        p.add("7")   
    if u in u_in + ["."] and r in r_in + ["."] and l not in l_in and d not in d_in:
        p.add("L")
    if l in l_in + ["."] and u in u_in + ["."] and r not in r_in and d not in d_in:
        p.add("J") 
    if l in l_in + ["."] and r in r_in + ["."] and u not in u_in and d not in d_in:
        p.add("-")
    if u in u_in + ["."] and d in d_in + ["."] and l not in l_in and r not in r_in:
        p.add("|")

    return p
def cost(c):
    match c:     
        case "|": 
            return 2
        case "-": 
            return 3
        case "F": 
            return 5
        case "7": 
            return 7
        case "L": 
            return 11
        case "J": 
            return 13
    assert False
def find(n):
    l,u,r,d = n


    if r in r_in and d in d_in and l not in l_in and u not in u_in:
        return "F"   
    if l in l_in and d in d_in and u not in u_in and r not in r_in:
        return "7"    
    if u in u_in and r in r_in and l not in l_in and d not in d_in:
        return "L"
    if l in l_in and u in u_in and r not in r_in and d not in d_in:
        return "J"  
    if l in l_in and r in r_in and u not in u_in and d not in d_in:
        return "-"
    if u in u_in and d in d_in and l not in l_in and r not in r_in:
        return "|"


    if l in l_block and u in u_block and r in r_in + ["."] and d in d_in + ["."]:
        return "F" 

    if l in l_in + ["."] and u in u_block and r in r_block and d in d_in + ["."]:
        return "7"

    if l in l_block and u in u_in + ["."] and r in r_in + ["."] and d in d_block:
        return "L"
  
    if l in l_in + ["."] and u in u_in + ["."] and r in r_block and d in d_block:
        return "J"    

    if l in l_in + ["."] and u in u_block and r in r_in + ["."] and d in d_block:
        return "-"
    
    if l in l_block and u in u_in + ["."] and r in r_block and d in d_in + ["."]:
        return "|"  
    else:
        return "."
def neighbours(coords):
    Done = False
    while not Done:
        changes = 0
        for x,y in coords:
            if coords[(x,y)] == ".":
                n = []
                for dx in dirs:
                    if (x+dx,y) in coords:
                        n.append(coords[(x+dx,y)])
                    else:
                        n.append('#')
                    if (x,y+dx) in coords:
                        n.append(coords[(x,y+dx)])            
                    else:
                        n.append('#') 
                new = find(n)
                if new != coords[(x,y)]:
                    changes +=1
                    coords[(x,y)] = new

        if changes == 0:
            Done = True
def calculate():
    tot = 0 
    for x,y in cs:
        c = cs[(x,y)]
        if c != "." and c != "#":
            pos = 1 + x*1000 + y
            tot += cost(c)*pos

    print(tot)
def neighbours_p2(coords):
    Done = False
    while not Done:
        changes = 0
        for x,y in coords:
            
            if coords[(x,y)] == ".":
                update_trace()

                n = []
                for dx in dirs:
                    if (x+dx,y) in coords:
                        if (x+dx,y) in membership:
                            n.append((coords[(x+dx,y)],{membership[(x+dx,y)]}))
                        else:
                            if coords[(x+dx,y)] == "#":
                                n.append((coords[(x+dx,y)],{None}))
                            else:
                                n.append((coords[(x+dx,y)],dotmem[(x+dx,y)]))

                    else:
                        n.append(('#',None))
                    if (x,y+dx) in coords:
                        if (x,y+dx) in membership:
                            n.append((coords[(x,y+dx)],{membership[(x,y+dx)]}))   
                        else:
                            if coords[(x,y+dx)] == "#":
                                n.append((coords[(x,y+dx)],{None}))
                            else:
                                n.append((coords[(x,y+dx)],dotmem[(x,y+dx)]))
                    else:
                        n.append(('#',None)) 
                new = find_p2(n)
                #print(new)
                if new != coords[(x,y)]:
                    changes +=1
                    coords[(x,y)] = new
                    #pboard(coords)
                    update_trace()
        if changes == 0:
            Done = True 
def find_p2(n):
    ll,uu,rr,dd = n
    l,lc = ll
    u,uc = uu
    r,rc = rr
    d,dc = dd

    ## Rule 1: toucking two open wires
    if r in r_in and d in d_in and l not in l_in and u not in u_in:
        return "F"   
    if l in l_in and d in d_in and u not in u_in and r not in r_in:
        return "7"    
    if u in u_in and r in r_in and l not in l_in and d not in d_in:
        return "L"
    if l in l_in and u in u_in and r not in r_in and d not in d_in:
        return "J"  
    if l in l_in and r in r_in and u not in u_in and d not in d_in:
        return "-"
    if u in u_in and d in d_in and l not in l_in and r not in r_in:
        return "|"

    # Rule 2: blocked on two sides 
    if l in l_block and u in u_block and r in r_in + ["."] and d in d_in + ["."]:
        return "F" 

    if l in l_in + ["."] and u in u_block and r in r_block and d in d_in + ["."]:
        return "7"

    if l in l_block and u in u_in + ["."] and r in r_in + ["."] and d in d_block:
        return "L"
  
    if l in l_in + ["."] and u in u_in + ["."] and r in r_block and d in d_block:
        return "J"    

    if l in l_in + ["."] and u in u_block and r in r_in + ["."] and d in d_block:
        return "-"
    
    if l in l_block and u in u_in + ["."] and r in r_block and d in d_in + ["."]:
        return "|"  
    
    # Rule 3: 1 wire, 2 open, 1 blocked, and 1 open is in same set

    if l in l_in:
        if u in u_block:
            if r == "." and d == ".":
                if not rc.isdisjoint(lc):
                    return "7"
                elif not dc.isdisjoint(lc):
                    return "-"
        if r in r_block:
            if u == "." and d == ".":
                if not uc.isdisjoint(lc):
                    return "7"
                elif not dc.isdisjoint(lc):
                    return "J"                
        if d in d_block:
            if u == "." and r == ".":
                if not uc.isdisjoint(lc):
                    return "-"
                elif not rc.isdisjoint(lc):
                    return "J"

    if u in u_in:
        if l in l_block:
            if r == "." and d == ".":
                if not rc.isdisjoint(uc):
                    return "|"
                elif not dc.isdisjoint(uc):
                    return "L"
        if r in r_block:
            if l == "." and d == ".":
                if not lc.isdisjoint(uc):
                    return "|"
                elif not dc.isdisjoint(uc):
                    return "J"                
        if d in d_block:
            if l == "." and r == ".":
                if not lc.isdisjoint(uc):
                    return "L"
                elif not rc.isdisjoint(uc):
                    return "J"
    

    if r in r_in:
        if l in l_block:
            if u == "." and d == ".":
                if not uc.isdisjoint(rc):
                    return "F"
                elif not dc.isdisjoint(rc):
                    return "L"
        if u in u_block:
            if l == "." and d == ".":
                if not lc.isdisjoint(rc):
                    return "F"
                elif not dc.isdisjoint(rc):
                    return "-"                
        if d in d_block:
            if l == "." and u == ".":
                if not lc.isdisjoint(rc):
                    return "L"
                elif not uc.isdisjoint(rc):
                    return "-"    

    if d in d_in:
        if l in l_block:
            if u == "." and r == ".":
                if not uc.isdisjoint(dc):
                    return "F"
                elif not rc.isdisjoint(dc):
                    return "|"
        if u in u_block:
            if l == "." and r == ".":
                if not lc.isdisjoint(dc):
                    return "F"
                elif not rc.isdisjoint(dc):
                    return "7"                
        if r in r_block:
            if l == "." and u == ".":
                if not lc.isdisjoint(dc):
                    return "|"
                elif not uc.isdisjoint(dc):
                    return "7"     
    
    return "."


for h in range(height):
    for w in range(width):
        cs[(w,h)] = data[h][w]
        

neighbours(cs)

empty=defaultdict(set)
tot = 0 
for x,y in cs:
    c = cs[(x,y)]
    if c != "." and c != "#":
        pos = 1 + x*1000 + y
        tot += cost(c)*pos
    if c == ".":
        empty[(x,y)] |= possible(x,y,cs)

print(tot)

update_trace()
neighbours_p2(cs)
neighbours(cs)
calculate()
