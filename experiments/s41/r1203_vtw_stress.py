# Round 1203: optimised R275-type local codegree test on the VTW blow-up of the circulant H = C_18({1,2,4,5,6,7,9})
# (k = 7, ties at first order). Blobs of size B, density p uniform on [0.4, 0.6] between adjacent blobs, 0 otherwise.
# Planted pair uniform among pairs between NON-ADJACENT DISTINCT blobs. Test g = OR_u (x_vu AND [codeg(v,u) >= theta2])
# at a fixed v (no degree gate needed: all vertices typical); discrepancy exact given X, maximised over theta2.
# Control: the same with H = C_13({1,2,3,5}) (k = 5, codegree margin 0 but triangle margin -2).
import numpy as np, networkx as nx
rng=np.random.default_rng(1203)
def run(nH,S,B,T):
    H=nx.to_numpy_array(nx.circulant_graph(nH,S)).astype(bool); m=nH*B; lab=np.repeat(np.arange(nH),B)
    nonadj=(~H)&~np.eye(nH,dtype=bool); nG=int(nonadj.sum()//2)*B*B
    v=0; hv=lab[v]; recs=[]
    for t in range(T):
        p=0.4+0.2*rng.random()
        pv=p*H[hv,lab]; row=rng.random(m)<pv; N=np.nonzero(row)[0]
        pr=p*H[lab[:,None],lab[None,N]]; A=rng.random((m,len(N)))<pr
        sub=np.triu(A[N,:],1); sub=sub|sub.T; A[N,:]=sub; A[N,np.arange(len(N))]=False
        cod=A.sum(1); Mx=cod[N].max()
        cand=np.nonzero(nonadj[hv,lab])[0]
        recs.append((Mx,np.sort(cod[cand])))
    maxc=max(r[1].max() for r in recs)+2; best=(0,None)
    for th2 in range(0,int(maxc)+1):
        tot=sum(len(cs)-np.searchsorted(cs,th2) for Mx,cs in recs if Mx<th2)
        d=tot/T/nG
        if d>best[0]: best=(d,th2)
    n=m*(m-1)/2
    return best[0]*n, best[1], m
out=[]
for nH,S,B in [(18,[1,2,4,5,6,7,9],40),(18,[1,2,4,5,6,7,9],80),(13,[1,2,3,5],60),(13,[1,2,3,5],120)]:
    nd,th,m=run(nH,S,B,300)
    out.append(f"H = C_{nH}({S}), blob size {B} (m = {m}): max over theta2 of n * discrepancy = {nd:.3f} (theta2 = {th})"); print(out[-1],flush=True)
open('experiments/s41/r1203_out.txt','w').write("\n".join(out)+"\n")
