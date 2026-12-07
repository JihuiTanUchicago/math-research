# True advantage of the STARS family (R434) versus its local overlap. All terms contain the edge kernel B = {x,y}:
#   A = [xy in G] AND R,  R = OR over stars of [c_i in S and some leaf v in S with c_i v in G],  P_X[R] = 1 - P0 (exact).
# Lemma GATE: adv(A) <= adv([xy]) * 1 + P_X[xy] * sup_K adv(R | K_B), and here the first term dominates:
#   adv(A) = P[{x,y} in K] (1 - p) (1 - P0) + (second-order terms from K meeting centres/leaves, each <= P0-sized effect).
# Threshold density: n = 10 * (number of vertices), k = 1 + 2 ln n / ln(1/p). Compare with g(4) and with g(4)(1 + Delta/mu).
import math
def g(x,n,k,p): return sum(math.comb(x,a)*p**(-math.comb(a,2))*math.perm(k,a)/math.perm(n,a) for a in range(2,x+1))
print("beta, p: n, k, first-term adv, g(4), adv/g(4), SM bound g(4)(1+Delta/mu) with Delta/mu ~ L1^2, overlap/true ratio")
for beta in (1e-3,1e-10,1e-30):
    L1=math.log(1/beta)
    for p in (0.3,0.2,0.1,0.05):
        d=math.floor(math.log(beta)/math.log(1-p**3)-1e-9)
        while (1-p**3)**d<=beta: d-=1
        f=1-p*p*(1-(1-p**3)**d)
        r=math.floor(math.log(beta)/math.log(f)-1e-9)
        while f**r<=beta: r-=1
        P0=f**r; V=r*(d+1)+2; n=10*V; k=1+2*math.log(n)/math.log(1/p)
        kk=round(k)
        adv=kk*(kk-1)/(n*(n-1))*(1-p)*(1-P0)
        second=r*(kk*(kk-1)/(n*(n-1)))*P0     # K meeting x and a centre: changes P[R] by at most P0-scale per star
        G=g(4,n,kk,p); mu_B=r*d*p**5; DoverMu=mu_B
        print(f"  beta={beta:g} p={p}: n={n:.2e} k={kk} adv~{adv:.3e} (+<= {second:.1e}) g(4)={G:.3e} adv/g={adv/G:.4f}  SM={G*(1+DoverMu):.3e}  SM/adv={G*(1+DoverMu)/adv:.0f}")
