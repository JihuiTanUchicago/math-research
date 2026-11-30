# case (b) in normal form: K1' (4-dim killer of T_C5, symplectic form w on it), l3 = x, m3 = z in V1 \ K1'.
import json, time, sys, os, itertools
exec(open('r90.py').read().split("\nif __name__=='__main__':")[0])
T1s=set(T1) if 'T1' in dir() else None
edges=[(0,1),(1,2),(2,3),(3,4),(4,0)]
T1=set((1<<i)|(1<<j)|(1<<(5+k)) for k,(i,j) in enumerate(edges))
prs4=list(itertools.combinations(range(4),2))
def symp4(c):
    pi=[[0]*4 for _ in range(4)]
    for n,(j,k) in enumerate(prs4):
        if (c>>n)&1: pi[j][k]=pi[k][j]=1
    form=lambda x,y: sum(pi[i][j] for i in range(4) for j in range(4) if (x>>i)&1 and (y>>j)&1)&1
    space=[1,2,4,8]; M=[]
    while space:
        x=space.pop(0); k=next((i for i,y in enumerate(space) if form(x,y)),None)
        if k is None: return None
        y=space.pop(k); M+=[x,y]
        space=[v^(x if form(v,y) else 0)^(y if form(v,x) else 0) for v in space]
    return M
def cands_for(B):
    # coordinates: K1' basis -> variables (pivots) inside V1 (10 vars)
    piv=echelon(B); Lp=sorted(piv); P=set(T1)
    for h,v in piv.items(): P=subst(P,h,v)        # now pivot variables ARE the reduced basis forms
    Lm=sum(1<<i for i in Lp); free=[i for i in range(10) if i not in piv]
    assert all(m&Lm for m in P)
    C=[set() for _ in Lp]
    for m in P:
        if bin(m&Lm).count('1')==1: xor(C[Lp.index((m&Lm).bit_length()-1)],m&~Lm)
    out=[]
    for c in range(1,64):
        M=symp4(c)
        if M is None: continue
        # forms l1,m1,l2,m2 = rows of M in the coordinate basis; D = M^{-T} C ; G = D0 D1 + D2 D3
        # compute D via solving: C_j = sum_a M[a]_j D_a
        Mi=[0]*4
        aug=[(sum(((M[a]>>j)&1)<<a for a in range(4)),1<<j) for j in range(4)]   # rows of M^T with identity
        for col in range(4):
            p=next(i for i in range(col,4) if (aug[i][0]>>col)&1); aug[col],aug[p]=aug[p],aug[col]
            for i in range(4):
                if i!=col and (aug[i][0]>>col)&1: aug[i]=(aug[i][0]^aug[col][0],aug[i][1]^aug[col][1])
        D=[set() for _ in range(4)]
        for a in range(4):
            for j in range(4):
                if (aug[a][1]>>j)&1: D[a]^=C[j]
        Gq=mul(D[0],D[1])^mul(D[2],D[3])
        # allowed z mod K1': z*G = 0 in the free variables
        zs=[]
        for zc in range(1,64):
            z=sum(1<<free[i] for i in range(6) if (zc>>i)&1)
            if not mul(Gq,lin(z)): zs.append(z)
        out.append((c,M,len(Gq),zs))
    return out,Lp,free
if __name__=='__main__':
    R4=json.load(open('r81_reps.json')); t0=time.time(); tot=0; nz=0; hist={}
    for B in R4:
        out,Lp,free=cands_for(B)
        for c,M,g,zs in out:
            tot+=len(zs)*16; hist[len(zs)]=hist.get(len(zs),0)+1
    print('symplectic structures:',sum(hist.values()),' histogram of #z mod K1 allowed:',dict(sorted(hist.items())))
    print('total candidates (K1 rep, w, z) incl. 16 lifts:',tot,'%.0fs'%(time.time()-t0))
