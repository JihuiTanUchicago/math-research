# Round 1181 (part 2): hill-climbing search for patterns P with chi(P) <= k-1 maximising the first-order host-domination
# constant C_P (definition in r1181_pattern_sup.py), on 8-10 vertices, to see whether sup C_P grows with |P|.
import numpy as np, itertools, time
rng=np.random.default_rng(1181)
def run(nv,k,alpha,iters,restarts,tlimit):
    q=k-2; K=q+1; x=(1-alpha)/q; w=np.array([alpha]+[x]*q); h=1-alpha**2-q*x**2
    C=np.array(list(itertools.product(range(K),repeat=nv)),dtype=np.int8)
    C=C[C[:,0]<=1]  # weak symmetry cut is invalid for weights; keep all instead
    C=np.array(list(itertools.product(range(K),repeat=nv)),dtype=np.int8)
    W=np.prod(w[C],axis=1); pairs=[(i,j) for i in range(nv) for j in range(i+1,nv)]
    S={e:(C[:,e[0]]==C[:,e[1]]) for e in pairs}; Z={e:(C[:,e[0]]==0)&(C[:,e[1]]==0) for e in pairs}
    def cp(E):
        if not E: return -1
        viol=np.zeros(len(C),np.int16)
        for e in E: viol+=S[e]
        hom=W[viol==0].sum()
        if hom==0: return -1
        num=sum(W[(viol==1)&Z[e]].sum() for e in E)   # viol==1 and the violated edge is e (Z[e] implies S[e])
        return (num/alpha**2)/(len(E)*hom/h)
    best=(-1,None); t0=time.time()
    for r in range(restarts):
        E=set(e for e in pairs if rng.random()<0.5); cur=cp(sorted(E))
        for it in range(iters):
            if time.time()-t0>tlimit: break
            e=pairs[rng.integers(len(pairs))]; E2=set(E); E2^={e}
            v=cp(sorted(E2))
            if v>=cur: E,cur=E2,v
        if cur>best[0]: best=(cur,sorted(E))
    return best
out=[]
for nv,k,alpha,iters,rs,tl in [(7,5,0.5,300,4,60),(8,5,0.5,300,4,90),(9,5,0.5,200,3,120),(8,6,0.5,150,3,120)]:
    c,E=run(nv,k,alpha,iters,rs,tl)
    out.append(f"nv={nv} k={k} alpha={alpha}: best C_P found {c:.3f} with {len(E)} edges: {E}"); print(out[-1],flush=True)
open('r1181_climb_out.txt','w').write("\n".join(out)+"\n")
