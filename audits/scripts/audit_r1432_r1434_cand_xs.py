#!/usr/bin/env python3
"""Second AI audit, run 107 (second unit): Sections 293-295 of proofs/MILESTONE_B_FILTERS_CLAUDE.md
(R475 CAND, R476 XS, R477 CHAIN85). Standard library only."""
import math, itertools
from math import comb, log10, lgamma, log
L10 = math.log(10)
def lC(n, k): return (sum(log(n - i) for i in range(k)) - lgamma(k + 1)) / L10
def lff(n, j): return sum(log10(n - i) for i in range(j))
P = {}
print("== A. N* table (R475 (v)) and XS table (R476 (i)) ==")
for bits, k in ((64, 44), (256, 177), (1024, 710)):
    n = 2**bits; lp = -lC(n, k) / comb(k, 2); P[bits] = (n, k, lp)
    row = [lff(k, l) - lff(n, l) - lp * comb(l, 2) for l in (3, 4, k // 2)]
    L2 = k // 2
    best = min((comb(a, 2) + comb(b, 2) - comb(o, 2), a, b, o) for a in range(3, L2 + 1) for b in range(a, L2 + 1)
               for o in range(0, a) if a + b - o == L2 + 1)
    stated = comb(L2 - 2, 2) + 3
    print(f"n=2^{bits} k={k}: log10 N* (l=3,4,k/2) = " + ", ".join(f"{x:.2f}" for x in row))
    print(f"   L2={L2}: stated min |E(H)| = {stated} (log10 p^ = {stated*lp:.1f}); true min over sizes in [3,L2], "
          f"|W| = L2+1: {best[0]} at (|T1|,|T2|,overlap) = {best[1:]} (log10 p^ = {best[0]*lp:.1f})")
for L2 in (6, 8, 10):   # full brute force also with |W| > L2 + 1
    best = min((comb(a, 2) + comb(b, 2) - comb(o, 2), a, b, o) for a in range(3, L2 + 1) for b in range(a, L2 + 1)
               for o in range(0, a) if a + b - o > L2)
    print(f"   L2={L2}: min |E(H)| over all first discarded unions: {best}; C(L2-2,2)+3 = {comb(L2-2,2)+3}")

print("== B. CAND (ii): exact P[no triangle in G(6,p)] against the displays ==")
V = range(6); E = list(itertools.combinations(V, 2)); eid = {e: i for i, e in enumerate(E)}
tris = [sum(1 << eid[e] for e in itertools.combinations(t, 2)) for t in itertools.combinations(V, 3)]
for p in (0.3, 0.5, 0.7):
    on = 0.0
    for x in range(1 << 15):
        if any(x & t == t for t in tris):
            c = bin(x).count("1"); on += p**c * (1 - p)**(15 - c)
    mu = 20 * p**3; D = sum(p**bin(s | t).count("1") for s in tris for t in tris if s != t and s & t)
    print(f"p={p}: exact P[on]={on:.4f}  mu={mu:.3f} Delta={D:.3f}  display mu^2/(mu+Delta)={mu*mu/(mu+D):.4f}  "
          f"Chebyshev 1-(mu+Delta)/mu^2={1-(mu+D)/mu**2:.4f}  exact P[off]={1-on:.4f} <= (1+Delta/mu)/mu={(1+D/mu)/mu:.4f}")

print("== C. CAND (iv): leaf selected by K (size bias). leaf_V = OR of the triangles on the first m vertices of V ==")
n, k, lp = P[64]; p = 10**lp; m = 14
Nt = comb(m, 3); mu = Nt * p**3; D = Nt * 3 * (m - 3) * p**5
harris = (1 - p**3)**Nt
pairs4 = Nt * 3 * (m - 3) // 2; pairs5 = Nt * 3 * comb(m - 3, 2) // 2; pairs6 = comb(Nt, 2) - pairs4 - pairs5
lE = max(log10(pairs4) + lff(k, 4) - lff(n, 4), log10(pairs5) + lff(k, 5) - lff(n, 5), log10(pairs6) + lff(k, 6) - lff(n, 6)) + log10(3)
print(f"n=2^64, k=44, p={p:.4f}, m={m}: N_total={Nt}, mu={mu:.3f} (>= 1), Delta={D:.3f}, (1+Delta/mu)/mu={(1+D/mu)/mu:.3f}")
print(f"   unconditional E_K[C(N(K),2)] <= 10^{lE:.1f}; displayed bound for the <= k leaves of the tree <= 10^{lE + log10(k*(1+D/mu)/mu):.1f}")
print(f"   but for K = V: N(K) = {Nt} >= 2 with certainty and P[leaf off in X] >= (1-p^3)^N (Harris) = {harris:.3f}")
print(f"   H5 of R477 for this leaf: E[C(N,2)] <= mu^(1-eps): yes; Delta/mu = {D/mu:.3f} <= mu^(eps/2) = {mu**0.25:.3f} (eps=1/2): {D/mu <= mu**0.25}")
print("   C1355 rate: 2 mu^(-eps/2) at mu = 2, eps = 1/2:", round(2 * 2**-0.25, 3), "(not n^(-Omega(1)) unless mu >= n^(Omega(1)))")
print("== D. R477 constant ==")
for bits in (64, 256, 1024):
    p = 10**P[bits][2]; print(f"n=2^{bits}: 1 - 3p^2 - 1/2 = {1 - 3*p*p - 0.5:.4f}")
