import itertools,random,json,collections,time
t0=time.time(); rng=random.Random(130)
def rk(rows):
    piv={};r=0
    for v in rows:
        while v:
            h=v.bit_length()-1
            if h in piv: v^=piv[h]
            else: piv[h]=v; r+=1; break
    return r
def mulrows(C,n,k):
    rows=[]
    for c in itertools.combinations(range(n),k):
        m=sum(1<<i for i in c); v=0
        for t in C:
            if not t&m: v^=1<<(t|m)
        rows.append(v)
    return rows
from math import comb
for n in (6,7,8,9,10,11,12):
    tri=[sum(1<<i for i in c) for c in itertools.combinations(range(n),3)]; d=collections.Counter()
    for _ in range(60 if n<11 else 8):
        C={m for m in tri if rng.random()<0.5}; d[comb(n,3)-rk(mulrows(C,n,3))]+=1
    print('n=%d dim E3=%d dim E6=%d  dim Ann_3 distribution:'%(n,comb(n,3),comb(n,6)),dict(sorted(d.items())),'%.0fs'%(time.time()-t0),flush=True)
# Theorem C cubic: is Ann_3 inside the tangent space gl_9.C ?
def vec(q): 
    v=0
    for m in q: v^=1<<m
    return v
def tangent(C):
    T=[]
    for i in range(9):
        for j in range(9):
            q=set()
            for t in C:
                if t>>i&1:
                    u=t^(1<<i)
                    if not u>>j&1: q^={u|(1<<j)}
            T.append(q)
    return T
def annbasis(C):
    tri=[sum(1<<i for i in c) for c in itertools.combinations(range(9),3)]
    piv={}; out=[]
    for i,m in enumerate(tri):
        v=0
        for t in C:
            if not t&m: v^=1<<(t|m)
        c=1<<i
        while v:
            h=v.bit_length()-1
            if h in piv: v^=piv[h][0]; c^=piv[h][1]
            else: piv[h]=[v,c]; break
        if not v: out.append({tri[i] for i in range(84) if c>>i&1})
    return out
for name,C in (('THM C',set(json.load(open('r117_C.json')))),('control',set(json.load(open('r125_control.json'))['C2']))):
    T=[vec(q) for q in tangent(C)]; ab=[vec(q) for q in annbasis(C)]
    rt=rk(T); print(name,'dim tangent gl9.C =',rt,' dim Ann_3 =',len(ab),' dim(Ann_3 + tangent) =',rk(T+ab),' so dim(Ann_3 ∩ tangent) =',rt+len(ab)-rk(T+ab))
