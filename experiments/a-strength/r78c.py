# Round 78c: for fixed pairing g and order-one choice sigma, finish orders 2,3,4.
import json, time, sys, itertools
import numpy as np
exec(open('r78b.py').read().split("\nif __name__=='__main__':")[0])
def finish(g,s,R=None,verbose=True):
    R=R or run(g,verbose=False)
    S=R['S']; L=S['L']; D0=S['D0']; unk=R['unk']
    vec=R['part']
    for k,v in enumerate(R['sig']):
        if (s>>k)&1: vec^=v
    D1=polys(vec,unk,L); PT=[polys(v,unk,L) for v in R['tau']]; nt=len(PT)
    pairsL=[(c1,c2) for c1 in range(6) for c2 in range(c1+1,6)]
    # unknown index: tau j -> j ; D2[a] coefficient n -> nt + 15*a + n
    nunk=nt+90
    eq={}
    def addc(key,bit): eq[key]=eq.get(key,0)^bit
    for i in range(3):
        A1=D1[2*i+1]; B1=D1[2*i]
        for m in mul(A1,B1): addc(('2',m),1)
        for j in range(nt):
            # tau directions have zero A-part
            assert not PT[j][2*i+1]
            for m in mul(A1,PT[j][2*i]): addc(('2',m),1<<(j+1))
        for n,(c1,c2) in enumerate(pairsL):
            mm=(1<<L[c1])|(1<<L[c2])
            for q in D0[2*i]: addc(('2',mm|q),1<<(nt+15*(2*i+1)+n+1))     # A_i^2 * B_i^0
            for q in D0[2*i+1]: addc(('2',mm|q),1<<(nt+15*(2*i)+n+1))
    for m in S['T3']: addc(('3',m),1)
    for a in range(6):
        for n,(c1,c2) in enumerate(pairsL):
            if a in (c1,c2): continue
            addc(('3',(1<<L[a])|(1<<L[c1])|(1<<L[c2])),1<<(nt+15*a+n+1))
    r=solve_affine(list(eq.values()),nunk)
    if r is None: return None
    part,basis=r
    return dict(part=part,basis=basis,D1=D1,PT=PT,S=S,nt=nt,pairsL=pairsL)
if __name__=='__main__':
    out=json.load(open('r78_order2.json'))
    g=tuple(out[0][0]); R=run(g,verbose=False)
    hist={}
    for s in R['good'][:40]:
        F=finish(g,s,R); d=None if F is None else len(F['basis']); hist[d]=hist.get(d,0)+1
    print('g',g,'dimension of (tau,A2,B2) affine space after deg2 + T3:',hist)
