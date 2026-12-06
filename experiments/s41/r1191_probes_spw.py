# Round 1191: probes on SPW. Lemma SP2 bound: discrepancy of [|x cap B| >= a] <= (2/(rho Delta |G_a|)) E_pi[e_B(a)/(1 + |B cap H_pi|)].
# We estimate the graph ratio R(B) = n * E_pi[e_B(a)/(1+|B cap H_pi|)] / |G_a| (Claim GR analogue: R(B) = O(1)) for
# probe families: cliques on U (|U| = 2..60), stars (t leaves), complete bipartite K_(s,s), random pair sets.
import numpy as np
rng=np.random.default_rng(1191)
def labels(m,q,wa):
    lab=np.where(rng.random(m)<wa,0,1+rng.integers(0,q,m)); return lab
def ratio(m,q,wa,pairs,T=4000):
    n=m*(m-1)/2; a=pairs[:,0]; b=pairs[:,1]; acc=0.0; Ga=0.0
    for t in range(T):
        lab=labels(m,q,wa); la=lab[a]; lb=lab[b]
        eB=np.sum((la==0)&(lb==0)); h=np.sum(la!=lb); na=np.sum(lab==0)
        Ga_t=na*(na-1)/2
        if Ga_t>0: acc+=eB/(1+h)/Ga_t
    return n*acc/T
out=[]
m,q,wa=200,10,0.3
fams=[]
for s in (2,3,5,10,20,40,60):
    U=np.arange(s); fams.append((f"clique |U|={s}",np.array([(i,j) for i in U for j in U if i<j])))
for t in (1,5,20,100):
    fams.append((f"star t={t}",np.array([(0,1+i) for i in range(t)])))
for s in (5,20,50):
    fams.append((f"K_(s,s) s={s}",np.array([(i,s+j) for i in range(s) for j in range(s)])))
for M in (10,200,2000):
    allp=np.array([(i,j) for i in range(m) for j in range(i+1,m)]); fams.append((f"random |B|={M}",allp[rng.choice(len(allp),M,replace=False)]))
for name,B in fams:
    r=ratio(m,q,wa,B,T=3000); out.append(f"m={m} q={q} w_a={wa} {name}: graph ratio R(B) = {r:.3f}"); print(out[-1],flush=True)
open('experiments/s41/r1191_out.txt','w').write("\n".join(out)+"\n")
