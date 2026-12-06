# Round 1222: single-threshold core collapsing on random overlapping DNFs over the H_97 VTW blow-up (B = 2, m = 194).
# Terms: triangles or K4's (w = 3 or 6 edges) on random vertex sets drawn from a pool of size P (smaller pool, more overlap).
# Given labels, pair probability p1 * A[label u, label v]. Collapse: for s = w down to 1, every edge set U of size s with
# link mass mu_U = sum_{T contains U} Pr[T - U] >= theta is collapsed (terms containing U form one group with core U).
# Report: lambda (term mass), ell = log(1/Pr[D = 0]) (Monte Carlo), lambda_C = sum_g Pr[core_g], Lambda = sum_g Pr[E_g],
# number of groups, and the ratios lambda/ell, lambda_C/ell, Lambda/ell.
import numpy as np, itertools, sys
from sympy import primitive_root
rng=np.random.default_rng(1222)
p,d=97,6
g=primitive_root(p); cls0=set((pow(g,d*i,p))%p for i in range((p-1)//d))
A=np.zeros((p,p),dtype=bool)
for x in range(p):
    for y in range(p):
        if x!=y and ((y-x)%p) not in cls0: A[x,y]=True
B=2; m=p*B
def run(kind,P,nterms,p1,theta,N=20000):
    lab=rng.permutation(np.repeat(np.arange(p),B))
    pool=rng.choice(m,P,replace=False)
    k=3 if kind=='tri' else 4
    terms=set()
    tries=0
    while len(terms)<nterms and tries<50*nterms:
        tries+=1
        vs=tuple(sorted(rng.choice(pool,k,replace=False)))
        E=tuple(sorted((a,b) for a,b in itertools.combinations(vs,2)))
        if all(A[lab[a],lab[b]] for a,b in E): terms.add(E)
    terms=sorted(terms); pr=p1
    # link masses and collapsing
    F={T:T for T in terms}   # original term -> current core (edge tuple)
    w=len(terms[0])
    for s in range(w,0,-1):
        cores=sorted(set(F.values()))
        cnt={}
        for c in cores:
            if len(c)<s: continue
            for U in itertools.combinations(c,s):
                cnt[U]=cnt.get(U,0.0)+pr**(len(c)-s)
        big=[U for U,v in cnt.items() if v>=theta and len(U)==s]
        # collapse: greedy in decreasing mass, each current core assigned to the first big U it contains
        big.sort(key=lambda U:-cnt[U]); bigset=set(big)
        newcore={}
        for c in cores:
            if len(c)<s: continue
            for U in itertools.combinations(c,s):
                if U in bigset and (len(c)>s or True):
                    newcore[c]=U; break
        F={T:newcore.get(c,c) for T,c in F.items()}
    groups={}
    for T,c in F.items(): groups.setdefault(c,[]).append(T)
    lam=len(terms)*pr**w
    lamC=sum(pr**len(c) for c in groups)
    # Monte Carlo
    edges=sorted(set(e for T in terms for e in T)); idx={e:i for i,e in enumerate(edges)}
    X=rng.random((N,len(edges)))<pr
    Tsat=np.ones((N,len(terms)),dtype=bool)
    for t,T in enumerate(terms):
        for e in T: Tsat[:,t]&=X[:,idx[e]]
    tpos={T:t for t,T in enumerate(terms)}
    Lam=0.0
    for c,Ts in groups.items():
        Lam+=Tsat[:,[tpos[T] for T in Ts]].any(axis=1).mean()
    pD0=1-Tsat.any(axis=1).mean()
    ell=np.log(1/max(pD0,1.0/N))
    return len(terms),len(groups),lam,ell,lamC,Lam,pD0
out=[]
for kind,P,nt,p1 in [('tri',40,200,0.3),('tri',40,600,0.3),('tri',25,400,0.5),('tri',60,1500,0.3),
                     ('k4',30,300,0.5),('k4',20,600,0.6),('k4',40,1500,0.5)]:
    for theta in (1.0,4.0):
        nt_,ng,lam,ell,lamC,Lam,pD0=run(kind,P,nt,p1,theta)
        line=(f"{kind} pool={P} terms={nt_} p1={p1} theta={theta}: groups={ng} lambda={lam:.3f} Pr[D=0]={pD0:.4f} ell={ell:.3f} "
              f"lambda_C={lamC:.3f} Lambda={Lam:.3f} | lambda/ell={lam/ell:.2f} lambda_C/ell={lamC/ell:.2f} Lambda/ell={Lam/ell:.2f}")
        out.append(line); print(line,flush=True)
open('experiments/s41/r1222_out.txt','w').write("\n".join(out)+"\n")
