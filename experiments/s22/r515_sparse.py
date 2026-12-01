"""Round 515: FQI in the sparse regime. Planted T = l1 cd + m1 ab + l2 bd + m2 ac (pairs (a l1 + ab)(a m1 + cd), (a l2 + ac)(a m2 + bd);
(S): ab.cd + ac.bd = 0) with random linear forms in n variables, plus the same construction with two independent blocks for s <= 4.
Measure: s(T) by SAT (is 1 pair impossible?), forced-quadric rank on the planted killer K = <l1, m1, l2, m2>, and on random 4-dim
superspaces/other killers found by sampling subspaces of K + <a,b,c,d>."""
import random, itertools, time
import r488
from r488 import rref, mul_lin, is_killer
from r487 import sat_decomp
from r514_forced import forced_rank
def lin_prod(f, g, n):  # product of two linear forms as a set of monomials
    return mul_lin({0}, f) and mul_lin(mul_lin({0}, f), g)
rng = random.Random(7)
for n in (10, 12):
    r488.N = n
    for trial in range(3):
        while True:
            F = [rng.randrange(1, 1 << n) for _ in range(8)]
            if len(rref(F)) == 8: break
        l1, m1, l2, m2, a, b, c, d = F
        ab, cd, ac, bd = (lin_prod(a, b, n), lin_prod(c, d, n), lin_prod(a, c, n), lin_prod(b, d, n))
        T = mul_lin(cd, l1) ^ mul_lin(ab, m1) ^ mul_lin(bd, l2) ^ mul_lin(ac, m2)
        Tset = {frozenset(i for i in range(n) if m >> i & 1) for m in T}
        t0 = time.time(); one = sat_decomp(Tset, n, 1, 200000)
        import r487
        s1 = 'SAT' if one else ('UNK' if r487.LAST_UNKNOWN else 'UNSAT')
        K = sorted(rref([l1, m1, l2, m2]))
        fr = forced_rank(T, K, n)
        # sample other 4-dim killers inside the 8-dim span of all forms
        span8 = sorted(rref(F)); hits = 0; fqi = 0
        for _ in range(3000):
            B = [r488.xorsum(span8[i] for i in range(8) if rng.random() < 0.5) for _ in range(4)]
            if len(rref(B)) < 4: continue
            if is_killer(T, B)[0]:
                hits += 1; fqi += forced_rank(T, sorted(rref(B)), n) == 4
        print(f'n={n} trial {trial}: |T|={len(T)}, 1 pair: {s1}, planted killer forced rank {fr}/4; sampled 4-dim killers in span: {hits}, FQI {fqi} ({time.time()-t0:.0f}s)', flush=True)
