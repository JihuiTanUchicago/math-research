# Round 1165: single-probe discrepancy of the giant-part CLIQUE witness (Lemma UNB).
# Exact bound: for a threshold-of-count test on probe B, discrepancy = P(e in B, |X cap B| = a-1)
#   <= E_pi[ |B cap G_pi| / |G_pi| * 1/(Delta (|B cap H_pi| + 1)) ]   (Beta integral: int_0^1 Bin(h,p)(j) dp = 1/(h+1)),
# G_pi = intra-giant pairs, H_pi = inter-part pairs, Delta = p1 - p0. Report n * Delta * E[...] over probe families.
import random, itertools
random.seed(1165)
m=200; k=12; alpha=0.5; n=m*(m-1)//2; T=400
def sample_pi():
    perm=list(range(m)); random.shuffle(perm); big=int(alpha*m)
    return {v:(0 if i<big else 1+(i-big)%(k-2)) for i,v in enumerate(perm)}
def stat(B):
    acc=0.0
    for _ in range(T):
        col=sample_pi()
        g=sum(1 for a,b in B if col[a]==col[b]==0)
        h=sum(1 for a,b in B if col[a]!=col[b])
        G=sum(1 for v in col if col[v]==0); G=G*(G-1)//2
        acc+= g/G/(h+1)
    return n*acc/T
fam={}
for u in (2,3,5,10,20,50,100,200):
    U=random.sample(range(m),u); fam[f"clique on {u} vertices"]=list(itertools.combinations(U,2))
fam["star of one vertex"]=[(0,j) for j in range(1,m)]
U=random.sample(range(m),50); W=[v for v in range(m) if v not in U][:150]
fam["complete bipartite 50 x 150"]=[(a,b) for a in U for b in W]
allp=list(itertools.combinations(range(m),2))
fam["random 30% of pairs"]=random.sample(allp,int(0.3*n))
fam["matching of size 100"]=[(2*i,2*i+1) for i in range(100)]
out=[f"m={m} k={k} alpha={alpha} n={n}, {T} partitions per probe: n * Delta * bound"]
for name,B in fam.items():
    out.append(f"{name} (|B|={len(B)}): {stat(B):.3f}")
    print(out[-1],flush=True)
open('r1165_out.txt','w').write("\n".join(out)+"\n")
