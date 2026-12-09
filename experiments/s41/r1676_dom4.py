"""Round 1676 (R717): (1) exhaustive check of rank dominance C1500 at d = 4 over all 2^24 normal forms, using |ker M_x| from the
pair masks of r1672_spectrum.py (r(x) = d - log2 |ker M_x|); (2) exact check of the t = 1 lemma: the set R1 = {x != 0 : rank M_x = 1}
is linearly independent (hence |R1| <= d), at d = 3 (all), d = 4 (all, from the same run), d = 5, 6 (random)."""
import itertools, random, sys
from math import comb
import numpy as np
from r1672_spectrum import masks
from r1669_step import alt
from r1675_dominance import ranks
from r1675_pointwise import rank2

def dominance_d4():
    d = 4; m = masks(d); E = 64
    cum = np.array([sum(comb(d, j) for j in range(t + 1)) for t in range(d + 1)])
    logk = {1: 0, 2: 1, 4: 2, 8: 3, 16: 4}
    fail = 0; r1fail = 0; maxR1 = 0
    m4 = [m[k].reshape(E, 16, 16) for k in range(d)]      # [a][x][z]
    for a0 in range(E):
        for a1 in range(E):
            ab = m4[0][a0] & m4[1][a1]                       # (16,16)
            full = ab[None, None] & m4[2][:, None] & m4[3][None, :]   # (64,64,16,16)
            ker = full.sum(axis=3)                           # (64,64,16)
            r = d - np.log2(ker).round().astype(np.int64)
            cnt = np.stack([(r <= t).sum(axis=2) for t in range(d + 1)], axis=2)
            fail += int((cnt > cum[None, None, :]).any(axis=2).sum())
            n1 = (r == 1).sum(axis=2); maxR1 = max(maxR1, int(n1.max()))
        if a0 % 16 == 15: print('progress a0 =', a0, 'failures so far', fail, file=sys.stderr, flush=True)
    return fail, maxR1

def r1_independent(A, d):
    r = ranks(A, d)
    R1 = [xi for xi in range(1, 2 ** d) if r[xi] == 1]
    return rank2(R1) == len(R1), len(R1)

def main():
    fail, maxR1 = dominance_d4()
    print('d = 4, all 16777216 normal forms: dominance failures %d; max |R1| = %d (bound d = 4)' % (fail, maxR1))
    rng = random.Random(1676)
    for d, mode in ((3, 'all'), (5, 2000), (6, 300)):
        e = d * (d - 1) // 2
        cases = itertools.product(range(2 ** e), repeat=d) if mode == 'all' else ([rng.randrange(2 ** e) for _ in range(d)] for _ in range(mode))
        n = bad = 0; mx = 0
        for bits in cases:
            ok, s = r1_independent([alt(d, b) for b in bits], d); n += 1; bad += not ok; mx = max(mx, s)
        print('d = %d (%s): forms %d; R1 dependent in %d; max |R1| = %d' % (d, mode, n, bad, mx))

if __name__ == '__main__':
    main()
