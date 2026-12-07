# Counterexample to the linear bound C1325' at an edge kernel (l = 4): H_B = r disjoint stars, centre c_i with d leaves.
# Members: B u {c_i, v}. Given K_B, centre c_i in S w.p. p^2, each leaf v needs v in S and edge c_i v: p^3, all independent, so
#   P[no member | K_B] = prod_i [1 - p^2 (1 - (1 - p^3)^d)]           (exact)
# Size-3 kernels: B + c_i (d members, sunflower, conditional p^3): non-robust iff (1 - p^3)^d > beta; B + v has one member.
# Choose d maximal with (1-p^3)^d > beta, then r maximal with the product > beta. mu_B = r d p^5. Exact arithmetic.
import math
print("p, beta: d, r, vertices, mu_B, mu_B/L1, mu_B/L1^2, P[no member|K_B]")
for beta in (1e-3,1e-10,1e-30):
    L1=math.log(1/beta)
    for p in (0.3,0.2,0.1,0.05):
        d=math.floor(math.log(beta)/math.log(1-p**3)-1e-9)
        while (1-p**3)**d<=beta: d-=1
        f=1-p*p*(1-(1-p**3)**d)
        r=math.floor(math.log(beta)/math.log(f)-1e-9)
        while f**r<=beta: r-=1
        mu=r*d*p**5
        print(f"  p={p} beta={beta:g}: d={d} r={r} vertices={r*(d+1)+2:.3e} mu_B={mu:.3f} mu_B/L1={mu/L1:.2f} mu_B/L1^2={mu/L1**2:.3f} P={f**r:.3e}")
