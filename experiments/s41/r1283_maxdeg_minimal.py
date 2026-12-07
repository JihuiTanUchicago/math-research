# F188: minimal repairs of size 3 for g = [max degree >= d] in G(n, 1/2).
# Lower bound for E[#minimal 3-repairs; g = 0]: on {maxdeg = d-2}, every U = {x, y, z} with deg x = d-2 and xy, xz absent is a minimal
# repair (no vertex has degree d-1, so no pair is a repair). Count sum_{x: deg x = d-2} C(n-1-deg x, 2) (sets counted once per such x; upper
# overcount at most 3, so divide by 3 for a safe lower bound).
# E[#absent pivotal pairs; g = 0] = (1-p) I(g): on {maxdeg = d-1}, absent pairs at vertices of degree d-1 (count with multiplicity <= 2: halve).
import numpy as np
rng=np.random.default_rng(1283)
for n in [100,200,400,800]:
    S=600 if n<=400 else 200
    md=[];data=[]
    for s in range(S):
        A=np.triu(rng.random((n,n))<0.5,1); A=A|A.T; deg=A.sum(1)
        data.append(deg); md.append(deg.max())
    d=int(np.median(md))+1
    M3=0.0; P=0.0
    for deg in data:
        m=deg.max()
        if m==d-2:
            x=deg[deg==d-2]; M3+=((n-1-x)*(n-2-x)/2).sum()/3
        if m==d-1:
            x=deg[deg==d-1]; P+=((n-1-x)).sum()/2
    M3/=S; P/=S
    print(f"n={n} d={d} Pr[maxdeg=d-2]={np.mean(np.array(md)==d-2):.3f} Pr[maxdeg=d-1]={np.mean(np.array(md)==d-1):.3f} "
          f"M3_lower={M3:.3g} pivotal_mass={P:.3g} ratio={M3/max(P,1e-12):.3g} ratio/n={M3/max(P,1e-12)/n:.3g}")
