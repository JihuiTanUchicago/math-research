# Depth-2 nested stars for l = 5 through an edge kernel B = {x,y}: centres c, sub-centres d (per c), leaves v (per (c,d)).
# Terms {x,y,c,d,v}. Exact conditional probabilities (all independent):
#   size-4 kernel B+c+d: L members, each p^4 given K_(B+c+d): non-robust iff (1-p^4)^L > beta;
#   size-3 kernel B+c:   prod over its D sub-centres of [1 - p^3 (1 - (1-p^4)^L)] > beta;
#   edge kernel B:       prod over R centres of [1 - p^2 (1 - prod_d[1 - p^3 (1 - (1-p^4)^L)])] > beta.
# (Other kernels have at most one sub-block and are non-robust as soon as p^3 < 1 - beta.)  mu_B = R D L p^9.
import math
print("beta, p: L, D, R, vertices, mu_B, mu_B/L1^3, log_n-equivalent (n = vertices): log(mu_B)/log(vertices)")
for beta in (1e-3,1e-10):
    L1=math.log(1/beta)
    for p in (0.3,0.2,0.1):
        L=math.floor(math.log(beta)/math.log(1-p**4)-1e-9)
        while (1-p**4)**L<=beta: L-=1
        sub=1-p**3*(1-(1-p**4)**L)
        D=math.floor(math.log(beta)/math.log(sub)-1e-9)
        while sub**D<=beta: D-=1
        cen=1-p*p*(1-sub**D)
        R=math.floor(math.log(beta)/math.log(cen)-1e-9)
        while cen**R<=beta: R-=1
        mu=R*D*L*p**9; V=R*(1+D*(1+L))+2
        print(f"  beta={beta:g} p={p}: L={L} D={D} R={R} vertices={V:.3e} mu_B={mu:.1f} mu_B/L1^3={mu/L1**3:.3f} log(mu_B)/log(V)={math.log(mu)/math.log(V):.3f}")
