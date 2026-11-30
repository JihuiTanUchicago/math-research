import json,itertools
def pm(P,Q):
    R=set()
    for a in P:
        for b in Q:
            if not a&b: R^={a|b}
    return R
def rk(rows):
    piv={};r=0
    for v in rows:
        while v:
            h=v.bit_length()-1
            if h in piv: v^=piv[h]
            else: piv[h]=v; r+=1; break
    return r
EPS=1<<9
def jac(C):
    rows=[]
    for i in range(9):
        for j in range(9):
            img={1<<i,EPS|(1<<j)}   # x_i -> x_i + eps x_j   (eps^2 = 0 holds in E automatically)
            R=set()
            for t in C:
                P={0}
                for b in range(9):
                    if t>>b&1: P=pm(P,img if b==i else {1<<b})
                R^=P
            d={m^EPS for m in R if m&EPS}; assert {m for m in R if not m&EPS}==set(C)
            v=0
            for m in d: v^=1<<m
            rows.append(v)
    return 81-rk(rows)
def stab(C):
    T=[]
    for i in range(9):
        for j in range(9):
            v=0
            for t in C:
                if t>>i&1:
                    u=t^(1<<i)
                    if not u>>j&1: v^=1<<(u|(1<<j))
            T.append(v)
    return 81-rk(T)
tests={'THM C':json.load(open('r117_C.json')),'control Cp':json.load(open('r125_control.json'))['Cp'],'control C2':json.load(open('r125_control.json'))['C2']}
for d in json.load(open('r136_top.json'))[:2]: tests['top %s'%str(d['key'][:2])]=d['C']
for k,C in tests.items(): print(k,'stab by derivation formula',stab(set(C)),'| by eps-substitution',jac(set(C)))
