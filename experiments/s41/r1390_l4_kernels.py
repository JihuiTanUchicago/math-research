# l = 4, kernel B = edge {x,y}. Members containing B are B u {u,v} with {u,v} an edge of a graph H_B on other vertices.
# Given K_B: S = common neighbourhood of B (each vertex w.p. p^2, independent), member uv present iff u,v in S and uv in G.
#   P[no member | K_B] = E_S[(1-p)^(e_H(S))]   (exact formula, Monte Carlo over S);  mu_B = e(H) p^5.
# Size-3 kernels B+u are sunflowers: non-robust iff (1-p^3)^(deg_H(u)) > beta.
# Maximise mu_B / ln(1/beta) over structured H subject to non-robustness of B and of all B+u.
import numpy as np, math, sys
rng=np.random.default_rng(1390)
beta=1e-3; L1=math.log(1/beta)
def p_none(adjfun,m,p,T=4000):
    tot=0.0
    for _ in range(T):
        S=np.nonzero(rng.random(m)<p*p)[0]
        e=adjfun(S); tot+=(1-p)**e
    return tot/T
def complete(m): return (lambda S: len(S)*(len(S)-1)/2), m*(m-1)/2, m-1
def bip(a,b):
    def f(S): sa=np.sum(S<a); return sa*(len(S)-sa)
    return f, a*b, max(a,b)
def cliques(r,s):
    def f(S): c=np.bincount(S//s,minlength=r); return float((c*(c-1)/2).sum())
    return f, r*s*(s-1)/2, s-1
def best(p):
    dmax=math.floor(math.log(beta)/math.log(1-p**3))   # size-3 kernel non-robust iff deg < this
    res=[]
    for name,gen in (("complete K_m",lambda t:complete(t)),("bipartite K_(t,t)",lambda t:bip(t,t)),("cliques of size 20",lambda t:cliques(t,20)),("bipartite K_(20,t)",lambda t:bip(20,t))):
        lo,hi=2,200000; bestv=None
        for _ in range(30):
            t=int(math.sqrt(lo*hi)) if hi/lo>2 else (lo+hi)//2
            f,e,deg=gen(t); m=(2*t if "bipartite K_(t" in name else (t*20 if "cliques" in name else (20+t if "K_(20" in name else t)))
            ok=deg<dmax and p_none(f,m,p,1500)>beta
            if ok: lo=t; bestv=(t,e*p**5,deg)
            else: hi=t
            if hi-lo<=1: break
        if bestv: res.append((name,bestv[0],bestv[1]/L1,bestv[2]))
    return dmax,res
print(f"beta={beta} ln(1/beta)={L1:.2f}")
for p in (0.3,0.2,0.1,0.05):
    dmax,res=best(p)
    print(f" p={p}: size-3 degree cap {dmax}; Janson-type ceiling 4 L1^2 / L1 = {4*L1:.1f}")
    for name,t,r,deg in res: print(f"    {name:20s}: t={t:7d} max deg {deg:7.0f}  mu_B/ln(1/beta) = {r:.3f}")
