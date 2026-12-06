# Round 1216: two-level hierarchies on a VTW blow-up of H_97 (B = 2), compared as WHOLE top-level group events (R288).
# Terms: triangle core K_i + edge (c, v) from a core vertex to a link vertex v + edge (v, w) from v to a petal vertex.
# Top groups = cores; reports n_H disc, Pr[D = 0], lambda, Lambda_top, and the proxy n_H disc / Lambda_top (bound 5 C).
import numpy as np, importlib.util
src=open('experiments/s41/r1215_vtw_grouping.py').read().split("out=[]")[0]
ns={}; exec(src,ns); run=ns['run']; pid=ns['pid']; m=ns['m']; rng=np.random.default_rng(1216); ns['rng']=rng
out=[]
for r,L2,P2 in [(2,6,6),(3,6,6),(2,10,6),(3,4,12)]:
    terms=[]; top=[]
    for i in range(r):
        c=rng.choice(m,3,replace=False); core=[pid(c[0],c[1]),pid(c[1],c[2]),pid(c[0],c[2])]
        for j in range(L2):
            cv=int(c[rng.integers(3)]); v=int(rng.choice([x for x in range(m) if x not in c]))
            for _ in range(P2):
                w=int(rng.choice([x for x in range(m) if x not in c and x!=v])); terms.append(core+[pid(cv,v),pid(v,w)]); top.append(i)
    # Pr[D = 0] estimate is implicit; compute lambda / Lambda via run
    nd,l,L=run(terms,top,1500)
    out.append(f"two-level VTW(H_97, m={m}) r={r} links={L2} petals/link={P2}: n_H*disc {nd:.3f}, lambda {l:.3f}, Lambda_top {L:.3f}; proxy n_H*disc/Lambda_top {nd/max(L,1e-9):.3f} (C about {nd/max(L,1e-9)/5:.2f})")
    print(out[-1],flush=True)
open('experiments/s41/r1216_out.txt','w').write("\n".join(out)+"\n")
