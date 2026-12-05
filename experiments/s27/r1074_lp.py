# Round 1074: rate-distance fixed point for q-ary linear codes [r, n, >= n].
# A bilinear algorithm of length r for multiplication in F_{q^n} gives an [r, n, >= n]_q code
# (fix x != 0: y -> xy is bijective, so at least n of the a_l(x) are nonzero).
# With delta = n/r and rate R = n/r we need R <= R_max(delta). Upper bounds on R_max:
#  - Plotkin (q-ary): R <= 1 - delta * q/(q-1)  (for delta < 1 - 1/q)
#  - MRRW first LP bound, q-ary form: R <= H_q( ((q-1) - (q-2)delta - 2 sqrt((q-1)delta(1-delta)))/q )
#  - Elias-Bassalygo: R <= 1 - H_q( theta - sqrt(theta(theta - delta)) ), theta = 1 - 1/q
from math import log, sqrt
def Hq(x, q):
    if x <= 0 or x >= 1: return 0.0 if x <= 0 else log(q - 1, q)
    return x*log(q-1, q) - x*log(x, q) - (1-x)*log(1-x, q)
def mrrw(d, q):
    t = ((q-1) - (q-2)*d - 2*sqrt((q-1)*d*(1-d)))/q
    return Hq(max(t, 0.0), q)
def elias(d, q):
    th = 1 - 1/q
    if d >= th: return 0.0
    return 1 - Hq(th - sqrt(th*(th-d)), q)
def plotkin(d, q):
    return max(0.0, 1 - d*q/(q-1))
def fixed_point(bound, q):
    # largest delta in (0, 1-1/q) with delta <= bound(delta); r >= n / delta
    lo, hi = 1e-9, 1 - 1/q - 1e-12
    # bound(d) - d is decreasing; find root
    for _ in range(200):
        mid = (lo+hi)/2
        if bound(mid, q) - mid > 0: lo = mid
        else: hi = mid
    return lo
for q in [2, 3, 4, 5, 7, 8, 9, 16]:
    out = []
    for name, b in [("plotkin", plotkin), ("elias", elias), ("mrrw", mrrw)]:
        d = fixed_point(b, q)
        out.append(f"{name}: delta*={d:.5f} r/n>={1/d:.4f}")
    print(f"q={q}: " + "; ".join(out))
