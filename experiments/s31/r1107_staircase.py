# Round 1107: exact survival probabilities (k = 1, block length L) for the staircase family: bottom gates
# b_r = [sum of block >= c_r], c_r = floor(L/2) - floor(m/2) + r (r = 0..m-1), middle gate = [sum_r (-1)^r b_r >= 1/2]
# (alternating staircase; m = L + 1 levels 0..L gives parity of the block). Under the restriction (one live variable,
# the other L - 1 uniform) the middle gate is non-constant iff the dead sum S satisfies S + 1 = c_r for some r.
from math import comb, sqrt
def pmf(L, s): return comb(L - 1, s) / 2 ** (L - 1) if 0 <= s <= L - 1 else 0.0
out = []
for L in (64, 256, 1024, 4096):
    for m in (1, 4, int(sqrt(L)), 4 * int(sqrt(L)), L + 1):
        if m == L + 1: cs = list(range(0, L + 1))
        else: cs = [L // 2 - m // 2 + r for r in range(m)]
        pmid = sum(pmf(L, c - 1) for c in cs)
        pbot = max(pmf(L, c - 1) for c in cs)
        out.append(f"L={L} m={m}: Pr[middle non-constant]={pmid:.4f}, m*Pr[best bottom]={m*pbot:.4f}, ratio={pmid/(m*pbot):.3f}, Pr[single bottom]<= {pbot:.4f} (sqrt(2/(pi L))={sqrt(2/(3.14159265*L)):.4f})")
        print(out[-1])
open('r1107_staircase.txt', 'w').write("\n".join(out) + "\n")
