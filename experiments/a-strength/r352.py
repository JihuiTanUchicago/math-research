# r352.py: problem (star) for small p by exhaustive search.  Field F_q, q = 2 or 4 (F_4 = {0,1,w,w+1} as 2-bit numbers).
# two-class: subspaces U_i, V_j of F_q^p with e_{i+j} in U_i + V_j;  three-class: also W_s with s = i + 2j.
import sys
from itertools import product
p=int(sys.argv[1]); q=int(sys.argv[2]); mode=sys.argv[3]
def fmul(a,b):
    if q==2: return a&b
    # F_4: bits (b1 b0) = b1*w + b0, w^2 = w + 1
    r=0
    if b&1: r^=a
    if b&2: r^=((a<<1)&3)^(3 if a&2 else 0)    # a*w: (a1 w + a0) w = a1 (w+1) + a0 w
    return r
B=1 if q==2 else 2
def vec(coords): 
    v=0
    for i,c in enumerate(coords): v|=c<<(B*i)
    return v
def coords(v): return [(v>>(B*i))&(q-1) for i in range(p)]
allv=[vec(c) for c in product(range(q),repeat=p)]
def add(u,v): return u^v
def smul(a,v): return vec([fmul(a,c) for c in coords(v)])
def span(gens):
    S={0}
    for g in gens:
        if g in S: continue
        S={add(s,smul(a,g)) for s in S for a in range(q)}
    return frozenset(S)
# all subspaces
subs=set()
def rec(S):
    if S in subs: return
    subs.add(S)
    for v in allv:
        if v not in S: rec(span(list(S)+[v])) if False else rec(frozenset(add(s,smul(a,v)) for s in S for a in range(q)))
rec(frozenset({0}))
subs=sorted(subs,key=len); dim={S:{1:0,q:1,q*q:2,q**3:3,q**4:4,q**5:5}[len(S)] for S in subs}
e=[vec([1 if c==i else 0 for c in range(p)]) for i in range(p)]
sums={}
def ssum(S,T):
    k=(S,T)
    if k not in sums: sums[k]=frozenset(add(s,t) for s in S for t in T)
    return sums[k]
print('p',p,'q',q,'subspaces',len(subs),flush=True)
best=10**9; bestsol=None
if mode=='two':
    for U in product(subs,repeat=p):
        cu=sum(dim[S] for S in U)
        if cu>=best: continue
        tot=cu; Vs=[]
        for j in range(p):
            for V in subs:     # sorted by size: first hit is minimal
                if all(e[(i+j)%p] in ssum(U[i],V) for i in range(p)): Vs.append(V); tot+=dim[V]; break
            if tot>=best: break
        else:
            best=tot; bestsol=(U,Vs); print('cost',best,'dims U',[dim[S] for S in U],'dims V',[dim[S] for S in Vs],flush=True)
else:
    for U in product(subs,repeat=p):
        cu=sum(dim[S] for S in U)
        if cu>=best: continue
        for Wt in product(subs,repeat=p):
            cw=cu+sum(dim[S] for S in Wt)
            if cw>=best: continue
            tot=cw; Vs=[]
            for j in range(p):
                for V in subs:
                    if all(e[(i+j)%p] in ssum(ssum(U[i],Wt[(i+2*j)%p]),V) for i in range(p)): Vs.append(V); tot+=dim[V]; break
                if tot>=best: break
            else:
                best=tot; bestsol=(U,Wt,Vs); print('cost',best,'dims U',[dim[S] for S in U],'W',[dim[S] for S in Wt],'V',[dim[S] for S in Vs],flush=True)
print('MINIMUM',mode,'p',p,'q',q,':',best,' (p^2 =',p*p,')')
def show(S): 
    b=[]
    for v in sorted(S):
        if v and v not in span(b): b.append(v)
    return [coords(v) for v in b]
for part in bestsol: print([show(S) for S in part])
