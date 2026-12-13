from collections import defaultdict
import portion as PP
import tqdm

class IntInterval(PP.AbstractDiscreteInterval):
    _step = 1

P = PP.create_api(IntInterval)
inp = open('2026/day11.txt').read().splitlines()
data = [d.split("= ")[1] + " else acc" if "if" in d else d.split("= ")[1] for d in inp]
inter = P.closed(2026,2026)
#print(inter)
conditions = defaultdict()
reachable = defaultdict(set)
for i,d in enumerate(reversed(inp)):
    _, expr = d.split("= ")


    if "if" in d:
        expr,cond = expr.split(" if ")
        _,sig,bound = cond.split(" ")
        if sig == "<":
            conditions[i] = (P.closedopen(int(bound),P.inf), P.openclosed(-P.inf,int(bound)-1))
        else:
            conditions[i] = (P.openclosed(-P.inf,int(bound)),P.closedopen(int(bound)+1,P.inf))

    
    if expr[0] == "a":
        num = -1*int(expr.split(" + ")[1])
        #print(expr,num)
        if i in conditions:
            noop = inter & conditions[i][0]
            #print(noop,inter,conditions[i])
            op = conditions[i][1]
            inter = inter.apply(lambda d: d.replace(upper=lambda x:x+num,lower= lambda x:x+num))
            op = inter & op
            #print("op",op)
            inter = noop | op

        else:
            inter = inter.apply(lambda d: d.replace(upper=lambda x:x+num,lower= lambda x:x+num))

    else: 
        num = int(expr.split(" - ")[0])
        #print(expr,num)
        if i in conditions:
            noop = inter & conditions[i][0]
            #print(noop,inter,conditions[i])
            inter = inter.apply(lambda d: d.apply(lambda x:(P.CLOSED,-x.upper,-x.lower,P.CLOSED)))
            inter = inter.apply(lambda d: d.replace(upper=lambda x:x+num,lower= lambda x:x+num))
            #print("op",conditions[i][1], "inter",inter)  
            op = inter & conditions[i][1]
            
            inter = noop | op
        else:
            
            inter = inter.apply(lambda d: d.apply(lambda x: (P.CLOSED,-x.upper,-x.lower,P.CLOSED)))
            # print(inter)
            inter = inter.apply(lambda d: d.replace(upper=lambda x:x+num,lower= lambda x:x+num))



    
    print(i,expr)

int_str = PP.to_string(inter)

tot = 0
for i in int_str.split(" | "):
    if len(i.split(",")) == 1:
        tot += 1
    else:
        a,b = i.split(",")
        print(b[:-1], a[1:],int(b[:-1]) - int(a[1:]))
        tot += int(b[:-1]) - int(a[1:])+1

print(tot)




# for d in data: acc = eval(d)

# for d in reversed(data):
