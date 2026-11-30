# r355.py: end-to-end numerical check of steps 1-2 of proofs/INVARIANT_LOWER_BOUND.md at p = 5 on an H-invariant lift:
# the orbit of the three-row gadget A = x0w3 + x2z0 + y3z4, B = x1w2 + x2z3 + x2z4 + y3w3 + y4z4 (r349).
# Checks: (1) the cross-pair blocks T_12, T_13, T_14 of the lift sum to the (1,1,1,1) part (rows 0,1,2 of Q_5);
# (2) over GF(16) (zeta of order 5) each block is supported on r2 + r3 + 2 r4 = 0 and is block diagonal as claimed, and the
# flattening rank over F_2 equals the sum of the block ranks; (3) the vectors at the points (r2, r4) add up to
# [a in rows] * zeta^{a (r2 + r4)}.
from itertools import product
p=5
# GF(16) = F_2[t]/(t^4+t+1); elements as 4-bit ints
def gmul(a,b):
    r=0
    while b:
        if b&1: r^=a
        b>>=1; a<<=1
        if a&16: a^=0b10011
    return r
def gpow(a,e):
    r=1
    for _ in range(e): r=gmul(r,a)
    return r
zeta=gpow(2,3)   # t has order 15, t^3 has order 5
assert gpow(zeta,5)==1 and zeta!=1
Z=[gpow(zeta,e) for e in range(5)]
def grank(M):
    M=[row[:] for row in M]; r=0
    for c in range(len(M[0]) if M else 0):
        piv=next((i for i in range(r,len(M)) if M[i][c]),None)
        if piv is None: continue
        M[r],M[piv]=M[piv],M[r]
        inv=next(x for x in range(1,16) if gmul(x,M[r][c])==1)
        M[r]=[gmul(inv,v) for v in M[r]]
        for i in range(len(M)):
            if i!=r and M[i][c]:
                f=M[i][c]; M[i]=[v^gmul(f,w) for v,w in zip(M[i],M[r])]
        r+=1
    return r
nm={'x':0,'y':1,'z':2,'w':3}
def parse(s): return [((nm[t[0]],int(t[1])),(nm[t[2]],int(t[3]))) for t in s.replace(' ','').split('+')]
A=parse('x0w3 + x2z0 + y3z4'); B=parse('x1w2 + x2z3 + x2z4 + y3w3 + y4z4')
sh=(0,1,1,2)
def tr(mon,t): return tuple((g,(i+t*sh[g])%p) for g,i in mon)
T={(1,):{}, (2,):{}, (3,):{}}      # key: partner group of x in the first pair; value: dict (a,b,c,d) -> parity
def add(d,k): d[k]=d.get(k,0)^1
for t in range(p):
    At=[tr(m,t) for m in A]; Bt=[tr(m,t) for m in B]
    for F,G in ((At,Bt),(Bt,At)):
        for m1 in F:
            for m2 in G:
                gs=sorted([m1[0][0],m1[1][0],m2[0][0],m2[1][0]])
                if gs!=[0,1,2,3]: continue
                if 0 not in (m1[0][0],m1[1][0]): continue      # F-part is the pair containing x
                partner=[g for g,_ in m1 if g!=0][0]
                idx=[None]*4
                for g,i in m1+m2: idx[g]=i
                add(T[(partner,)],tuple(idx))
tot={}
for d in T.values():
    for k,v in d.items():
        if v: tot[k]=tot.get(k,0)^1
target={(a,b,(a+b)%p,(a+2*b)%p) for a in (0,1,2) for b in range(p)}
print('(1) T_12 + T_13 + T_14 == rows 0,1,2 of Q_5 :',{k for k,v in tot.items() if v}==target)
def fourier(d):
    X={}
    for r2,r3,r4 in product(range(p),repeat=3):
        for a in range(p):
            s=0
            for (aa,b,c,dd),v in d.items():
                if v and aa==a: s^=Z[(-r2*b-r3*c-r4*dd)%p]
            if s: X[(a,r2,r3,r4)]=s
    return X
def f2rank(rows):
    b=[]
    for v in rows:
        for w in b: v=min(v,v^w)
        if v: b.append(v)
    return len(b)
okall=True; vec={}
for (partner,),d in T.items():
    X=fourier(d)
    supp_ok=all((r2+r3+2*r4)%p==0 for (a,r2,r3,r4) in X)
    # flattening rank over F_2: rows (a, partner index), columns the other two
    pos={1:(1,(2,3)),2:(2,(1,3)),3:(3,(1,2))}[partner]
    rows={}
    for (a,b,c,dd),v in d.items():
        if not v: continue
        idx=(a,b,c,dd); rkey=(a,idx[pos[0]]); ckey=(idx[pos[1][0]],idx[pos[1][1]])
        rows[rkey]=rows.get(rkey,0)^(1<<(ckey[0]*p+ckey[1]))
    rk2=f2rank(list(rows.values()))
    # block ranks in the Fourier basis: block index = Fourier index of the partner group
    rsum=0
    for blk in range(p):
        M=[[0]*p for _ in range(p)]
        for (a,r2,r3,r4),v in X.items():
            r=(None,r2,r3,r4)
            if r[partner]!=blk: continue
            col=r4 if partner in (1,2) else r2           # free parameter inside the block
            M[a][col]=v
        rsum+=grank(M)
    for (a,r2,r3,r4),v in X.items(): vec[(a,r2,r4)]=vec.get((a,r2,r4),0)^v
    print('(2) block of x with %s: support on r2+r3+2r4=0: %s; F_2 flattening rank %d; sum of block ranks %d'%('xyzw'[partner],supp_ok,rk2,rsum))
    okall&=supp_ok and rk2==rsum
good=all(vec.get((a,r2,r4),0)==(Z[(a*(r2+r4))%p] if a in (0,1,2) else 0) for a in range(p) for r2 in range(p) for r4 in range(p))
print('(3) sum of the three block vectors at (r2,r4) equals [a<3]*zeta^{a(r2+r4)} :',good,'| all checks:',okall and good)
