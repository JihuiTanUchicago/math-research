"""Round 518: numerical check of R084 (full = min_a (a + min_{codim a} S22(Q|V'))) for random Q in Lambda^4 F2^n, n = 6, 7, using the exterior
analogue (restriction to V' = kernel of a forms: substitute). Restriction of an exterior form to V' = { l_1 = .. = l_a = 0 } is computed by
eliminating pivot variables (quotient by the forms)."""
import random, itertools, time
import r488
from r488 import rref, substitute, subspaces
from r518_ext_full import s22, full
rng = random.Random(3)
def restrict(Q, P, n):
    r488.N = n
    img = [1 << i for i in range(n)]
    for r in rref(P): p = r.bit_length() - 1; img[p] = r ^ (1 << p)
    Qb = {sum(1 << i for i in m) for m in Q}
    R = substitute(Qb, img)
    return {frozenset(i for i in range(n) if m >> i & 1) for m in R}
import sys
for n in map(int, sys.argv[1:] or ["6", "7"]):
    for tr in range(4):
        Q = {frozenset(q) for q in itertools.combinations(range(n), 4) if rng.random() < 0.5}
        t0 = time.time(); f = full(Q, n); s = s22(Q, n)
        best = s
        for a in (1, 2):
            if a >= best: break
            m = min(s22(restrict(Q, P, n), n) for P in subspaces(list(range(n)), a))
            best = min(best, a + m)
        print(f'n={n} trial {tr}: |Q|={len(Q)} S22={s} full={f} restriction formula min_a(a+S22|codim a)={best} -> {"OK" if best == f else "MISMATCH"} ({time.time()-t0:.0f}s)', flush=True)
