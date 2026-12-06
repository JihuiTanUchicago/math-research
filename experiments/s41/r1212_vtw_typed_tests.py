# Round 1212: tests that try to exploit inferable pair types on a VTW blow-up of H_61 (p = 61, d = 6; random blob labels,
# blob size B). At a fixed vertex v, for each candidate u the statistics
#   codeg(v,u); tri(v,u) = edges inside N(v) cap N(u); twin(v,u) = number of TWINS of v (vertices w with codeg(v,w)
#   >= theta_twin, a monotone certificate of 'same blob') adjacent to u; twinco(v,u) = max over twins w of v of codeg(w,u)
# are combined with x_vu in g_S = OR_u (x_vu AND [S(v,u) >= theta]); discrepancy exact given X (count of planted pairs at
# v that flip g), maximised over theta; n * disc reported. Planted pairs: u in a blob non-adjacent to v's blob.
import numpy as np, networkx as nx
from sympy import primitive_root
rng=np.random.default_rng(1212)
p_H,d=61,6
g=primitive_root(p_H); C0=set(pow(g,6*i,p_H) for i in range((p_H-1)//6)); S=set(range(1,p_H))-C0
AH=np.zeros((p_H,p_H),bool)
for x in range(p_H):
    for s in S: AH[x,(x+s)%p_H]=True
NA=(~AH)&~np.eye(p_H,dtype=bool)
def run(B,T):
    m=p_H*B; recs={k:[] for k in ('codeg','tri','twin','twinco')}
    nGtot=0
    for t in range(T):
        lab=rng.permutation(np.repeat(np.arange(p_H),B)); p=0.4+0.2*rng.random()
        P=p*AH[lab[:,None],lab[None,:]]; A=np.triu(rng.random((m,m))<P,1); A=A|A.T; Ai=A.astype(np.float32)
        v=0; Nv=np.nonzero(A[v])[0]
        cod=Ai@Ai[v]
        M=Ai[:,Nv]; tri=((M@Ai[np.ix_(Nv,Nv)])*M).sum(1)/2
        twin_thr=np.sort(cod[lab!=lab[v]])[-1]+1        # oracle-free in principle: threshold above all non-twin codegrees
        tw=np.nonzero((cod>=twin_thr))[0]; tw=tw[tw!=v]
        twin=Ai[:,tw].sum(1) if len(tw) else np.zeros(m)
        twinco=(Ai@Ai[tw].T).max(1) if len(tw) else np.zeros(m)
        plant=NA[lab[v],lab]; nG=int(plant.sum()); nGtot+=nG
        for name,stat in (('codeg',cod),('tri',tri),('twin',twin),('twinco',twinco)):
            Mx=stat[Nv].max() if len(Nv) else -1
            recs[name].append((Mx,np.sort(stat[plant]),nG))
    n=m*(m-1)/2; out=[]
    # discrepancy: planted pair uniform over all planted-type pairs of the graph; pairs at v are a 2/m fraction
    for name,rr in recs.items():
        allv=np.unique(np.concatenate([r[1] for r in rr])); best=(0,None)
        for th in allv:
            tot=sum(len(cs)-np.searchsorted(cs,th) for Mx,cs,nG in rr if Mx<th)
            dsc=tot/T/(nGtot/T*m/2)
            if dsc*n>best[0]: best=(dsc*n,float(th))
        out.append((name,best))
    return m,out
res=[]
for B in (10,20):
    m,out=run(B,60)
    for name,(val,th) in out: res.append(f"H_61 blow-up B={B} (m={m}): test x_vu AND [{name} >= theta]: max n*disc = {val:.3f} (theta = {th})")
    print("\n".join(res[-4:]),flush=True)
open('experiments/s41/r1212_out.txt','w').write("\n".join(res)+"\n")
