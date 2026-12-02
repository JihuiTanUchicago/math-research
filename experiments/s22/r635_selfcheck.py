# Self-check (round 635): tightness (injective constant-sum labelling, implies antichain) of the supports
# used in R100, R101, R114/R119/R126/R127, R128, R129, R130, R132, and the projection hypotheses of R097 (R101).
import random, itertools, numpy as np, sys
sys.path.insert(0,'.')
import r625_srasym as A
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import r626_order3 as B
from fractions import Fraction
def tight(E):
    # labels l_f(v), constraint sum_f l_f(e_f) = 1 for all e; take a random point of the affine solution set
    k=len(E[0]); keys=sorted({(f,e[f]) for e in E for f in range(k)},key=str); idx={x:i for i,x in enumerate(keys)}
    M=np.zeros((len(E),len(keys)))
    for r,e in enumerate(E):
        for f in range(k): M[r,idx[(f,e[f])]]=1
    b=np.ones(len(E))
    x0,res,rk,sv=np.linalg.lstsq(M,b,rcond=None)
    if np.abs(M@x0-b).max()>1e-8: return False
    # nullspace
    u,s,vt=np.linalg.svd(M); null=vt[(s>1e-9).sum():]
    for seed in range(5):  # generic point of the solution space; several draws to avoid numerical near-ties
        x=x0+(null.T@np.random.default_rng(seed).standard_normal(null.shape[0]) if len(null) else 0)
        if all(min(np.diff(sorted(x[idx[key]] for key in keys if key[0]==f)),default=1)>1e-7 for f in range(k)): return True
    return False
def antichain_proj(E,coords):
    P=[tuple(e[c] for c in coords) for e in E]
    if len(set(P))<len(P): return "not injective"
    return "tight" if tight(P) else "NOT tight (antichain unknown)"
rng=random.Random(635); report=[]
def rand3col(nv,p):
    col=[rng.randrange(3) for _ in range(nv)]
    return col,[(u,v) for u in range(nv) for v in range(u+1,nv) if col[u]!=col[v] and rng.random()<p]
# R100 / R130
ok100=ok130=0; N=30
for _ in range(N):
    col,G=rand3col(7,0.5)
    E=[]
    for i,(u,v) in enumerate(G):
        e=[None]*3; e[col[u]]=('g',u); e[col[v]]=('g',v); e[3-col[u]-col[v]]=('p',i); E.append(tuple(e))
    ok100+=tight(E)
    ok130+=tight(E+[(('d',j),)*3 for j in range(4)])
report.append(f"R100 graph tensors tight: {ok100}/{N}; R130 padded: {ok130}/{N}")
# R101: d-coloured graph, d=4,5: projection to parts 0,1,2 injective and tight
for d in (4,5):
    okp=0
    for _ in range(N):
        nv=8; col=[rng.randrange(d) for _ in range(nv)]
        G=[(u,v) for u in range(nv) for v in range(u+1,nv) if col[u]!=col[v] and rng.random()<0.5]
        E=[]
        for i,(u,v) in enumerate(G):
            e=[('p',i,f) for f in range(d)]; e[col[u]]=('g',u); e[col[v]]=('g',v); E.append(tuple(e))
        okp+= antichain_proj(E,(0,1,2))=="tight"
    report.append(f"R101 d={d}: projection to parts 1-3 injective and tight: {okp}/{N}")
# R114/R119/R126/R127/R132: k-partite simple hypergraph + private index; and padded
for k in (3,4):
    ok=okpad=okproj=0
    for _ in range(N):
        n=4; E0=sorted({tuple(rng.randrange(n) for _ in range(k)) for _ in range(10)})
        E=[tuple(('v',x) for x in e)+(('p',i),) for i,e in enumerate(E0)]
        ok+=tight(E); okpad+=tight(E+[(('d',j),)*(k+1) for j in range(3)])
        okproj+= antichain_proj(E,(0,1,k))=="tight"
    report.append(f"R114 k={k}: full support tight {ok}/{N}; padded (R132) {okpad}/{N}; projection to parts 1,2,D tight {okproj}/{N} (R097 route, superseded)")
# R128
ok=0
for _ in range(N):
    col,G=rand3col(6,0.5)
    if not G: ok+=1; continue
    E,nv=A.build(G,col,3); ok+=tight(E)
report.append(f"R128 hub+star supports tight: {ok}/{N}")
# R129
ok=0; cnt=0
for _ in range(N):
    n=4; G0=[(u,v) for u in range(n) for v in range(u+1,n) if rng.random()<0.6]
    if not G0: continue
    E,Nv,kk,col=B.build(G0,n,1); cnt+=1; ok+=tight(E)
report.append(f"R129 subdivided join + stars tight: {ok}/{cnt}")
print("\n".join(report))
