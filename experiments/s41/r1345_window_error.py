# Amplification constants for transferring approximation errors to the top-window mass.
# Naive: window(g) = a_g(k) - P_{v_c}[a_g](k) with Lagrange weights through 0..v_c: sum |weights| = B(k, v_c + 1) - 1,
#   B(k, v0) = 1 + sum_{i < v0} C(k, i) C(k - i - 1, v0 - i - 1)  (TAILF).
# Split (Lemma WERR): window(g) = Tail_5(g) - middle_{5..v_c}(g); Tail_5 uses only i < 5 and i = k (weight B(k, 5)),
#   middle is bounded by Corollary CS with W_v(g) <= E_W g^2.
import math
def B(k,v0): return 1+sum(math.comb(k,i)*math.comb(k-i-1,v0-i-1) for i in range(v0))
for n,t,vc in [(10**4,23,18),(10**6,35,30),(10**9,54,48),(10**12,73,67)]:
    N=n*(n-1)/2; k=t
    print(f"n={n:.0e} k={k} v_c={vc}: naive amplification B(k, v_c+1) = {B(k,vc+1):.3e} (N = {N:.2e}); split: B(k, 5) = {B(k,5):.3e}")
