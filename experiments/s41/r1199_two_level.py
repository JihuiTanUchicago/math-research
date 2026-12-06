# Round 1199: per-level constants of hierarchical sunflower DNFs on SPW. Level-1 groups: core = triangle K_i on fixed
# vertices; links = level-2 sunflowers: sub-core = edge (c, v) from a core vertex c to a new vertex v, petals = edges from
# v to random outside vertices. Terms = K_i + (c, v) + (v, w). Measures n * disc / Lambda_top (top groups = K_i with any
# term satisfied) and compares with one-level sunflowers (r1197: about 5).
import numpy as np, importlib.util, sys
spec=importlib.util.spec_from_file_location('r1197','experiments/s41/r1197_lambda_check.py')
rng=np.random.default_rng(1199)
def pid(a,b,m):
    a,b=min(a,b),max(a,b); return a*m-a*(a+1)//2+(b-a-1)
src=open('experiments/s41/r1197_lambda_check.py').read().split("out=[]")[0]
ns={}; exec(src,ns); run=ns['run']; ns['rng']=rng
out=[]; m,q,wa,rho=80,4,0.3,0.5
for r,L2,P2 in [(3,5,8),(3,10,8),(6,5,8),(3,5,20)]:
    terms=[]; top=[]; mid=[]
    for i in range(r):
        c=list(map(int,rng.choice(m,3,replace=False))); core=[pid(c[0],c[1],m),pid(c[1],c[2],m),pid(c[0],c[2],m)]
        for j in range(L2):
            cv=c[int(rng.integers(3))]; v=int(rng.choice([x for x in range(m) if x not in c]))
            for _ in range(P2):
                w=int(rng.choice([x for x in range(m) if x not in c and x!=v]))
                terms.append(core+[pid(cv,v,m),pid(v,w,m)]); top.append(i); mid.append((i,j))
    nd,l,Lt=run(m,q,wa,rho,terms,top,1500)
    rng2=np.random.default_rng(11990+r+L2+P2); ns['rng']=rng2
    nd2,l2,Lm=run(m,q,wa,rho,terms,mid,1500); ns['rng']=rng
    out.append(f"two-level r={r} links={L2} petals/link={P2}: n*disc {nd:.2f} (rerun {nd2:.2f}), lambda {l:.2f}, Lambda_top {Lt:.3f}, Lambda_mid {Lm:.3f}; n*disc/Lambda_top {nd/max(Lt,1e-9):.2f}, n*disc/Lambda_mid {nd2/max(Lm,1e-9):.2f}, n*disc/lambda {nd/max(l,1e-9):.2f}")
    print(out[-1],flush=True)
open('experiments/s41/r1199_out.txt','w').write("\n".join(out)+"\n")
