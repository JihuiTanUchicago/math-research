# Round 1167: step 2a of the ChatGPT round-24 sprinkling theorem for the CLIQUE witness CW (giant part alpha):
# for a probe B of size beta*n, |B cap H_pi| (inter-part pairs of B) should be >= half its mean with probability
# 1 - exp(-Omega(m)). Worst natural probe: the clique on the smallest vertex set U with C(|U|,2) >= beta*n.
import numpy as np
rng=np.random.default_rng(1167)
out=[]
alpha=0.5; beta=0.1; T=20000
for m,k in [(40,6),(80,8),(160,10),(320,12)]:
    n=m*(m-1)//2; u=int(np.ceil((1+np.sqrt(1+8*beta*n))/2))
    big=int(alpha*m)
    lab=np.empty(m,int)
    counts=[]
    for t in range(T):
        perm=rng.permutation(m)
        lab[perm[:big]]=0; lab[perm[big:]]=1+np.arange(m-big)%(k-2)
        L=lab[:u]
        _,c=np.unique(L,return_counts=True)
        intra=(c*(c-1)//2).sum()
        counts.append(u*(u-1)//2-intra)
    counts=np.array(counts); E=counts.mean(); B=u*(u-1)//2
    out.append(f"m={m} k={k}: probe = clique on {u} vertices (|B|={B} >= beta n = {beta*n:.0f}); mean |B cap H| = {E:.1f} ({E/B:.3f} |B|); min over {T} partitions = {counts.min()} ({counts.min()/B:.3f} |B|); fraction below mean/2 = {np.mean(counts<E/2):.5f}")
    print(out[-1],flush=True)
open('r1167_out.txt','w').write("\n".join(out)+"\n")
