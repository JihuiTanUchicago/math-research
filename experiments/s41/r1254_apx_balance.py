# Round 1254: balance of the approximation method at constant density (F180).
# Monomial (edge-set) approximators of width l (edges): robust-sunflower size bound L(l) = l! (2 ln(1/eps)/p)^l (Rossman;
# Alweiss-Lovett-Wu-Zhang type bounds improve l! to (C log l)^l, also tested). Truncation of a product of two width-l monomials
# costs up to L^2 * p^(l+1) per gate (random law). Report min over l of L(l)^2 p^(l+1) for eps = 1/N^3, i.e. whether any width
# makes truncation error < 1.
import math
for p in [0.5, 0.25]:
    for e in [6, 12, 24, 48]:
        n = 10.0**e; N = n*n/2; leps = 3*math.log(N)
        best = {}
        for name, Lf in [("l!", lambda l: math.lgamma(l+1) + l*math.log(2*leps/p)),
                         ("(C log l)^l, C=1", lambda l: l*math.log(max(1.0, math.log(l+1))) + l*math.log(2*leps/p))]:
            m = min((2*Lf(l) + (l+1)*math.log(p), l) for l in range(1, 4000))
            best[name] = m
        print(f"p={p} n=1e{e}: min_l ln(L^2 p^(l+1)) = " + "; ".join(f"{k}: {v[0]:.1f} at l={v[1]}" for k, v in best.items()), flush=True)
