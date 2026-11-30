# r358.py: best finite configurations for the point-set step of R037/R038.
# Points (i,j) in Z^2 with i in A, j in B, i + lam*j in S (|A|,|B|,|S| <= m0); g0 = number of distinct values of
# tau = i + (lam-1)*j on these points.  Exponent of the lower bound: 2 - log(m0)/log(g0).
import sys,math
from itertools import combinations
lam=int(sys.argv[1]); m0=int(sys.argv[2]); N=int(sys.argv[3])
best=(0,None)
for A in combinations(range(1,N),m0-1):
    A=(0,)+A
    for B in combinations(range(1,N),m0-1):
        B=(0,)+B
        by={}
        for i in A:
            for j in B: by.setdefault(i+lam*j,set()).add(i+(lam-1)*j)
        vals=list(by)
        if len(vals)<=m0: cands=[tuple(vals)]
        else:
            # keep the m0 classes giving the largest union: exhaustive if few, else greedy
            cands=combinations(vals,m0) if math.comb(len(vals),m0)<=3000 else None
        if cands is None:
            S=[];U=set()
            for _ in range(m0):
                v=max((v for v in vals if v not in S),key=lambda v:len(by[v]-U)); S.append(v); U|=by[v]
            g=len(U); cfg=(A,B,tuple(S))
        else:
            g=0;cfg=None
            for S in cands:
                U=set()
                for v in S: U|=by[v]
                if len(U)>g: g=len(U); cfg=(A,B,S)
        if g>best[0]: best=(g,cfg)
g,cfg=best
print('lambda',lam,'m0',m0,'grid',N,': g0 =',g,'config A,B,S =',cfg,'exponent 2 - log m0/log g0 = %.4f'%(2-math.log(m0)/math.log(g)))
