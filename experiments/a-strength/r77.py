# Round 77: order-one solution spaces for the 1344 survivors; then order two.
import json, time, sys, itertools, random
exec(open('r76b.py').read().split("if __name__=='__main__':")[0])
def setup(f,comb):
    y=f.bit_length()-1
    Tf=subst(T,y,f); L=Kstar+[y]
    pi=[[0]*6 for _ in range(6)]
    for n,(j,k) in enumerate(pairs):
        if (comb>>n)&1: pi[j][k]=pi[k][j]=1
    Nr=symp_basis(pi); Ninv=inv_T(Nr)
    Np=[sum(((Ninv[j]>>a)&1)<<j for j in range(6)) for a in range(6)]
    Lm=sum(1<<i for i in L)
    img=[sum(1<<L[a] for a in range(6) if (Np[a]>>j)&1) for j in range(6)]
    out=set()
    for m in Tf:
        P={m&~Lm}
        for j in range(6):
            if (m>>L[j])&1: P=mul(P,lin(img[j]))
        for x in P: xor(out,x)
    Tn=out
    Wv=[i for i in range(N) if not (Lm>>i)&1]
    D0=[set() for _ in range(6)]; T2=set(); T3=set()
    for m in Tn:
        c=bin(m&Lm).count('1')
        if c==1: xor(D0[L.index((m&Lm).bit_length()-1)],m&~Lm)
        elif c==2: T2.add(m)
        elif c==3: T3.add(m)
    return dict(L=L,Lm=Lm,Wv=Wv,D0=D0,T2=T2,T3=T3,Tn=Tn,img=img,y=y,f=f)
def solve_affine(eqs,nunk):
    # eqs: ints, bit0 = constant, bit n+1 = unknown n.  returns (particular, basis) or None
    piv={}
    for v in eqs:
        while v>1:
            h=v.bit_length()-1
            if h in piv: v^=piv[h]
            else: piv[h]=v; break
        if v==1: return None
    # back-substitute: reduced form
    hs=sorted(piv)
    for h in hs:
        for g in hs:
            if g>h and (piv[g]>>h)&1: piv[g]^=piv[h]
    free=[n for n in range(nunk) if (n+1) not in piv]
    def sol(assign):   # assign: mask over unknown bits (n+1) for free vars
        x=assign
        for h in hs:
            v=piv[h]
            # x_h = const + sum of free vars in v
            val=(v&1)^(bin((v>>1<<1)&~(1<<h)&x).count('1')&1)
            if val: x|=1<<h
        return x
    part=sol(0); basis=[sol(1<<(n+1))^part for n in free]
    return part,basis
def order1(S):
    L,Wv,D0=S['L'],S['Wv'],S['D0']
    unk=[(a,c,w) for a in range(6) for c in range(6) for w in Wv]
    eq={}
    for n,(a,c,w) in enumerate(unk):
        bit=1<<(n+1)
        if c!=a:
            m=(1<<L[a])|(1<<L[c])|(1<<w); eq[m]=eq.get(m,0)^bit
        for q in D0[a^1]:
            if not (q>>w)&1:
                key=('s',(1<<L[c])|(1<<w)|q); eq[key]=eq.get(key,0)^bit
    for m in S['T2']: eq[m]=eq.get(m,0)^1
    r=solve_affine(list(eq.values()),len(unk))
    return unk,r
if __name__=='__main__':
    cands=json.load(open('r76_pass1.json'))
    hist={}; t0=time.time()
    for f,comb in cands:
        S=setup(f,comb); unk,r=order1(S)
        d=len(r[1]); hist[d]=hist.get(d,0)+1
    print('d1 histogram',dict(sorted(hist.items())),'%.0fs'%(time.time()-t0))
    print('distinct f:',len(set(f for f,c in cands)), sorted(set(f for f,c in cands)))
