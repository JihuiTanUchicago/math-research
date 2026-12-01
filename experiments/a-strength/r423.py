# r423.py (round 407): audit of R059 families (A) and (B): compute the yzw-part of the span (combinations whose
# non-yzw part vanishes) and compare with the claimed spans <g1,g2,h,h'> (A) and <K,Q> (B).
import sys,random
src=open('r405.py').read().split("hist={}; best=(0,None)")[0]
exec(src)
isyzw=lambda c: len({x//p for x in c})==3
idx={}
def bit(c):
    if c not in idx: idx[c]=len(idx)
    i=idx[c]
    return (1<<(2*i)) if isyzw(c) else (1<<(2*i+1))  # interleave; we sort by kind below
def vec(t,m,mm):
    v=set()
    for u in (m,mm):
        if t not in u:
            c=canon((t,)+u); v^={c}
    return v
def yzw_span(P,Pp):
    gens=[]
    for (m,mm) in (P,Pp):
        for t in range(n):
            v=vec(t,m,mm)
            if v: gens.append(v)
    allc=sorted({c for g in gens for c in g},key=lambda c:(isyzw(c),c))  # non-yzw first = high bits
    pos={c:i for i,c in enumerate(reversed(allc))}
    ny=sum(1 for c in allc if isyzw(c))
    B=[]
    for g in gens:
        x=0
        for c in g: x|=1<<pos[c]
        for b in B: x=min(x,x^b)
        if x: B.append(x); B.sort(reverse=True)
    # reduce fully, keep those with leading bit in yzw region (positions < ny)
    Y=[b for b in B if b.bit_length()<=ny]
    inv={i:c for c,i in pos.items()}
    return [frozenset(inv[i] for i in range(ny) if b>>i&1) for b in Y]
def rank(vs):
    allc=sorted({c for v in vs for c in v}); pos={c:i for i,c in enumerate(allc)}; B=[]
    for v in vs:
        x=0
        for c in v: x|=1<<pos[c]
        for b in B: x=min(x,x^b)
        if x: B.append(x); B.sort(reverse=True)
    return len(B)
random.seed(1); G=lambda g,i: g*p+i
okA=okB=0; badA=badB=0
for trial in range(300):
    gs=random.sample(range(3),3); S,A,Bg=gs
    u,u2,al,be=G(S,random.randrange(p)),G(S,random.randrange(p)),G(A,random.randrange(p)),G(Bg,random.randrange(p))
    if u==u2: continue
    srt=lambda m: tuple(sorted(m))
    Pp=(srt((u,al)),srt((u2,be))); P=(srt((u,be)),srt((u2,al)))
    Ysp=yzw_span(P,Pp)
    g1=frozenset([canon((be,u,al))]); g2=frozenset([canon((be,u2,al))])
    claimed_rank=rank([set(x) for x in Ysp]); 
    # claim: unit vectors in span are only g1,g2 -> check every yzw class unit vector membership
    units=[c for c in {c for v in Ysp for c in v} if rank([set(x) for x in Ysp]+[{c}])==claimed_rank]
    if set(units)<= {canon((be,u,al)),canon((be,u2,al))} and claimed_rank<=4: okA+=1
    else: badA+=1
    # family B
    X,Y_,Z=gs; a1,a2,bY,bZ=G(X,random.randrange(p)),G(Y_,random.randrange(p)),G(Y_,random.randrange(p)),G(Z,random.randrange(p))
    Pp=(srt((a1,a2)),srt((bY,bZ))); P=(srt((a1,bY)),srt((a1,bZ)))
    if a2==bY: continue
    Ysp=yzw_span(P,Pp); K=canon((a1,bY,bZ)); Q=canon((a2,a1,bZ))
    ok=rank([set(x) for x in Ysp])==rank([set(x) for x in Ysp]+[{K},{Q}])==rank([{K},{Q}])
    if ok: okB+=1
    else: badB+=1
print('p',p,'lambda',lam,'family A: claim holds',okA,'fails',badA,'| family B: span = <K,Q>:',okB,'fails',badB)
