"""Round 507: for T in {A, B}: for subspaces P of V (dim p <= 3), deficiency delta = (6 - p) - ess(T mod P) (essential variables of the
reduced cubic). Graph shapes of Lemma SPLIT with (a, b, c), c = 6 - a - b >= 3, need delta1(P1) >= b and delta2(P2) >= a and T1 mod P1,
T2 mod P2 equivalent cubics in c essential variables."""
import r488
from r488 import subspaces, substitute, ess_dim, rref
r488.N = 6
from collections import Counter
def reduce(T, P):
    img = [1 << i for i in range(6)]
    for r in rref(P):
        p = r.bit_length() - 1; img[p] = r ^ (1 << p)
    # substitute iteratively (rref rows have distinct pivots, no pivot appears in another row)
    return substitute(T, img)
for name, Tl in [('A', [(0,2,4),(0,2,5),(0,3,5),(1,2,5),(1,3,4)]), ('B', [(0,4,5),(1,2,3)])]:
    T = {sum(1 << a for a in m) for m in Tl}
    for p in range(0, 4):
        c = Counter()
        for P in (subspaces(list(range(6)), p) if p else [[]]):
            R = reduce(T, P)
            e = ess_dim(R) if R else 0
            c[(6 - p) - e] += 1
        print(name, 'dim P =', p, 'deficiency histogram', dict(sorted(c.items())), flush=True)
