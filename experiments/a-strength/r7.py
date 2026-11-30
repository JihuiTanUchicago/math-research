from dc import subspaces, rank_basis
import random, itertools
rng=random.Random(3)
n=6
subs={d:subspaces(n,d) for d in range(0,n+1)}
def span(bs):
    s=[0]
    for b in bs: s+= [x^b for x in s]
    return s
def apply(A,w):  # A: list of row bitmasks (alternating matrix), w vector -> A w
    return sum(((bin(A[i]&w).count("1")&1)<<i) for i in range(n))
def randalt(p):
    A=[0]*n
    for i in range(n):
        for j in range(i):
            if rng.random()<p: A[i]|=1<<j; A[j]|=1<<i
    return A
viol=0;tot=0;stats={}
for t in range(300):
    m=rng.choice([1,2,3,4]); As=[randalt(rng.choice([0.15,0.3,0.6])) for _ in range(m)]
    if not any(any(A) for A in As): continue
    ncrk=n; alpha=0
    for d in range(n+1):
        for B in subs[d]:
            img=rank_basis([apply(A,b) for A in As for b in B])
            ncrk=min(ncrk,n-d+len(img))
            if d>alpha:
                # isotropic: b^T A b' = 0 for basis pairs
                if all(bin(apply(A,b)&b2).count("1")%2==0 for A in As for b in B for b2 in B): alpha=d
    k=n-alpha; tot+=1
    if not (ncrk<=2*k and k<=ncrk): viol+=1; print("VIOLATION",ncrk,k)
    stats[(ncrk,k)]=stats.get((ncrk,k),0)+1
print("instances",tot,"violations",viol)
print("(ncrk, min isotropic codim) counts:",sorted(stats.items()))
