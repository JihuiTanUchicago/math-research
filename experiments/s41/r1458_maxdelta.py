# Round 1458: product-measure character biases Delta(S) = E_K[(-1)^a (1-2p)^(s-a)] - (1-2p)^s, a = |S cap E(K)|,
# for stars, matchings and cliques, compared with the bound 2 min(1, s (k/n)^2 (1+o(1))) and (1-2p)^(s-C(k,2)).
from mpmath import mp, mpf, binomial as B, exp
mp.dps=50
p=exp(-2); q=1-2*p
def star(n,k,t):
    v=t+1; tot=mpf(0)
    for c in (0,1):
        for r in range(t+1):
            if c+r>k: continue
            w=B(t,r)*B(n-v,k-c-r)/B(n,k); a=r if c else 0
            tot+=w*(-1)**a*q**(t-a)
    return tot-q**t
def matching(n,k,s):
    # s disjoint edges: a = number of edges with both ends in K; vertices 2s
    tot=mpf(0); v=2*s
    for j in range(0,min(v,k)+1):
        pj=B(v,j)*B(n-v,k-j)/B(n,k)
        # given j of the 2s vertices in K (uniform subset), distribution of a = edges fully inside: hypergeometric pairing count
        # E[(-1)^a q^(s-a)] computed by inclusion over pairs: count subsets of size j with exactly a full pairs
        for a in range(0,min(s,j//2)+1):
            rem=j-2*a
            if rem> s-a: continue
            ways=B(s,a)*B(s-a,rem)*2**rem
            tot+=pj*ways/B(v,j)*(-1)**a*q**(s-a)
    return tot-q**s
def clique(n,k,v):
    s=v*(v-1)//2; tot=mpf(0)
    for j in range(0,min(v,k)+1):
        pj=B(v,j)*B(n-v,k-j)/B(n,k); a=j*(j-1)//2
        tot+=pj*(-1)**a*q**(s-a)
    return tot-q**s
for n,dl in [(10**4,0.3),(10**6,0.3),(10**6,0.45)]:
    k=round(n**dl); kn2=(mpf(k)/n)**2
    print(f"n={n} k={k} (k/n)^2={float(kn2):.2e}")
    for name,f,args,s in [("edge",clique,2,1),("star t=8",star,8,8),("matching s=8",matching,8,8),("K4",clique,4,6),("K8",clique,8,28)]:
        d=f(n,k,args); print(f"   {name:13s} |Delta|={float(abs(d)):.3e}   bound 2 s (k/n)^2 = {float(2*s*kn2):.3e}")
