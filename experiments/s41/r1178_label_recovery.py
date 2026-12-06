# Round 1178: the giant-part witness reveals every vertex label from X alone.
# Classifier 1: degree threshold (giant vertices have degree about (1-alpha) m p).
# Classifier 2: recover the giant set as the vertices with no X-neighbour among the high-confidence giant set (greedy).
import numpy as np
rng=np.random.default_rng(1178)
out=[]
for m,k,alpha,p in [(100,6,0.5,0.6),(200,6,0.5,0.6),(400,8,0.5,0.6),(400,8,0.6,0.5)]:
    errs=[]; errs2=[]
    for t in range(20):
        perm=rng.permutation(m); lab=np.empty(m,int); big=int(alpha*m)
        lab[perm[:big]]=0; lab[perm[big:]]=1+np.arange(m-big)%(k-2)
        inter=lab[:,None]!=lab[None,:]
        A=np.triu((rng.random((m,m))<p)&inter,1); A=A|A.T
        deg=A.sum(1); gi=(lab==0)
        thr=0.5*((1-alpha)*m*p+(1-(1-alpha)/(k-2))*m*p)
        guess=deg<thr
        errs.append(np.mean(guess!=gi))
        # refinement: vertices with fewer than 2 neighbours inside the guessed giant set are giant
        inside=A[:,guess].sum(1)
        guess2=inside<2
        errs2.append(np.mean(guess2!=gi))
    out.append(f"m={m} k={k} alpha={alpha} p={p}: label error, degree threshold {np.mean(errs):.4f}; after one refinement {np.mean(errs2):.4f} (20 graphs)")
    print(out[-1],flush=True)
open('r1178_out.txt','w').write("\n".join(out)+"\n")
