# Round 1477: level condition. For bad S0 and M = A_(S0+u+v): y(S0 - w) = y(S0) - 1 iff removing w lowers rank(M) by 2
# iff every vector of ker(M) vanishes at w (w outside the kernel support). Test, and test whether level drop implies surplus.
import itertools, sys, io, contextlib, random
sys.path.insert(0,'experiments/s41')
with contextlib.redirect_stdout(io.StringIO()):
    from r1461_pivot import adj_from, sub_rank
    from r1472_canon import data, pivots
import numpy as np
def kernel_support(a,V):
    n=len(V); M=np.array([[(a[x]>>y)&1 for y in V] for x in V],dtype=np.int64).reshape(n,n)
    # row reduce to find kernel basis
    R=M.copy(); piv=[]; r=0
    for c in range(n):
        p=[i for i in range(r,n) if R[i,c]]
        if not p: continue
        R[[r,p[0]]]=R[[p[0],r]]
        for i in range(n):
            if i!=r and R[i,c]: R[i]^=R[r]
        piv.append(c); r+=1
    free=[c for c in range(n) if c not in piv]; supp=set()
    for f in free:
        x=np.zeros(n,np.int64); x[f]=1
        for i,c in enumerate(piv): x[c]=R[i,f]
        supp|={V[j] for j in range(n) if x[j]}
    return supp
tot=0; lev_mism=0; drop_nosurplus=0; drops=0
def run(graphs):
    global tot,lev_mism,drop_nosurplus,drops
    for a in graphs:
        if sub_rank(a,list(range(len(a))))==0: continue
        for (u,v) in pivots(a):
            D=data(a,u,v)
            for S0,(y,x0,c) in D.items():
                if x0!=y-1: continue
                supp=kernel_support(a,sorted(S0)+[u,v])
                for w in S0:
                    T=S0-{w}; actual=D[T][0]==y-1; pred=w not in supp; tot+=1; lev_mism+=actual!=pred
                    if actual: drops+=1; drop_nosurplus+= D[T][2]==0
N=6; pairs=list(itertools.combinations(range(N),2))
run(adj_from(N,[pairs[t] for t in range(len(pairs)) if code>>t&1]) for code in range(1,1<<len(pairs)))
random.seed(1477); p7=list(itertools.combinations(range(7),2))
run(adj_from(7,[e for e in p7 if random.random()<random.choice([0.3,0.5,0.7])]) for _ in range(800))
print(f"(bad S0, w) pairs: {tot}; level-criterion mismatches: {lev_mism}; level drops: {drops}, of which without surplus: {drop_nosurplus}")
