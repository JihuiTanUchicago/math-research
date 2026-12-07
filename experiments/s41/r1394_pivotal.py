# Lemma PIV: adv(A) <= sum_(a>=2) [k]_a/[n]_a E_X[N_a], N_a = number of a-vertex sets V' with A(N) = 0 and A(N + E(V')) = 1.
# Check for triangle families (all 3-subsets of a u-window, the R429 clique family), n = 60, k = 6, threshold density.
# For triangles: pivotal pairs = missing pairs uv completing a family triangle; pivotal 3-sets <= family triangles (when A(N)=0)
# plus 3-sets containing a pivotal pair (already counted at a = 2 as a superset, bounded by (u-2) N_2; we use the exact count
# of 3-sets V' with A(N + E(V')) = 1 restricted to subsets of the window).
import numpy as np, itertools, math, sys
rng=np.random.default_rng(1394)
n=60; k=6; p=n**(-2/(k-1)); M=int(sys.argv[1])
f2=k*(k-1)/(n*(n-1)); f3=f2*(k-2)/(n-2)
for u in (8,10,12,15):
    W=np.arange(u); N2=0; N3=0; offc=0; hitX=0; hitY=0
    tri=list(itertools.combinations(range(u),3))
    for _ in range(M):
        A=np.triu(rng.random((u,u))<p,1); A=A|A.T
        has=any(A[a,b] and A[a,c] and A[b,c] for a,b,c in tri)
        if has: hitX+=1; continue
        offc+=1
        # pivotal pairs: missing uv with a common neighbour w (completes triangle uvw)
        C=(A.astype(int)@A.astype(int))
        piv2=[(a,b) for a in range(u) for b in range(a+1,u) if not A[a,b] and C[a,b]>0]
        N2+=len(piv2)
        # pivotal 3-sets: adding the clique on V' creates a triangle: V' contains a pivotal pair, or V' itself
        P2=set(piv2); cnt=0
        for V in tri:
            a,b,c=V
            if (a,b) in P2 or (a,c) in P2 or (b,c) in P2: cnt+=1; continue
            cnt+=1   # V itself becomes a triangle
        N3+=cnt
    # true adv by MC with planted K (uniform k-set of [n], part inside the window planted)
    for _ in range(M):
        A=np.triu(rng.random((u,u))<p,1); A=A|A.T
        K=rng.choice(n,k,replace=False); KU=K[K<u]
        for a,b in itertools.combinations(KU,2): A[a,b]=A[b,a]=True
        if any(A[a,b] and A[a,c] and A[b,c] for a,b,c in tri): hitY+=1
    adv=(hitY-hitX)/M; EN2=N2/M; EN3=N3/M
    print(f"u={u}: P_X[A]={hitX/M:.3f} true adv={adv:+.4f} (se~{math.sqrt(0.5/M):.4f})  E N2={EN2:.2f} E N3={EN3:.1f}  PIV bound={f2*EN2+f3*EN3:.4f} (pairs {f2*EN2:.4f}, triples {f3*EN3:.4f})")
