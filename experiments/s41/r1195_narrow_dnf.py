# Round 1195: random narrow DNFs (depth-2 circuits with small AND terms on random vertices) on SPW and, as control, the
# giant-part witness. Terms: copies of a small pattern (edge, path P3, triangle, K_(1,3), C4, K4 minus edge) on uniformly
# random vertex tuples; number of terms chosen so that Pr[D(X) = 0] is about 1/2. Influences computed exactly given X:
# direction i flips D iff D(X) = 0 and some term misses exactly the pair i.
#   avg_G Inf = E[1{D=0} |S1 cap G| ] / |G|      (G = pairs inside the planted part)
#   avg_H Inf = E[1{D=0} sum_{j in S1 cap H, absent} beta_j] / E[sum_{j in H absent} beta_j]   (Russo weights beta)
import numpy as np
rng=np.random.default_rng(1195)
PATTERNS={'edge':[(0,1)],'P3':[(0,1),(1,2)],'tri':[(0,1),(1,2),(0,2)],'star3':[(0,1),(0,2),(0,3)],
          'C4':[(0,1),(1,2),(2,3),(3,0)],'K4-e':[(0,1),(0,2),(0,3),(1,2),(1,3)]}
def pid(a,b,m):
    a,b=min(a,b),max(a,b); return a*m-a*(a+1)//2+(b-a-1)
def run(mode,m,q,wa,rho,pat,T,nterms):
    E=PATTERNS[pat]; nv=1+max(max(e) for e in E)
    terms=[]
    for _ in range(nterms):
        vs=rng.choice(m,nv,replace=False); terms.append([pid(vs[a],vs[b],m) for a,b in E])
    terms=np.array(terms)
    iu=np.triu_indices(m,1); P=len(iu[0])
    accG=0.0; accH=0.0; normH=0.0; zeros=0
    for t in range(T):
        p=0.4+0.2*rng.random()
        lab=np.where(rng.random(m)<wa,0,1+rng.integers(0,q,m)); la=lab[iu[0]]; lb=lab[iu[1]]
        host=la!=lb; insideA=(la==0)&(lb==0)
        if mode=='spw': dens=np.where(host,np.where((la==0)|(lb==0),rho*p,p),0.0); beta=np.where(host,np.where((la==0)|(lb==0),rho,1.0),0.0)
        else: dens=np.where(host,p,0.0); beta=np.where(host,1.0,0.0)
        X=rng.random(P)<dens
        miss=(~X[terms]).sum(1)
        ab=(~X)&host; normH+=beta[ab].sum()
        if (miss==0).any(): continue
        zeros+=1
        one=terms[miss==1]; mrow=~X[one]; S1=np.unique(one[mrow])
        nG=insideA.sum()
        if nG>0: accG+=np.isin(np.nonzero(insideA)[0],S1).sum()/nG
        accH+=beta[S1][host[S1]].sum()
    infG=accG/T; infH=accH/max(normH,1e-9)
    return zeros/T, infG, infH
out=[]
for mode,wa in (('giant',0.5),('spw',0.3)):
    for pat,nt in (('edge',3),('P3',6),('tri',10),('star3',12),('C4',30),('K4-e',60)):
        for m in (60,120):
            z,g,h=run(mode,m,4,wa,0.5,pat,1500,nt*(m//60))
            out.append(f"{mode} m={m} pattern={pat} terms={nt*(m//60)}: Pr[D=0] {z:.2f}; avg_G Inf {g:.3e}, avg_H Inf {h:.3e}, ratio {g/max(h,1e-12):.2f}")
            print(out[-1],flush=True)
open('experiments/s41/r1195_out.txt','w').write("\n".join(out)+"\n")
