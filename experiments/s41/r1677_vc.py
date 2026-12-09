"""Round 1677: VC-dimension of R_t = {x : rank M_x <= t} (as subsets of [d] via supports) versus t.
Sauer-Shelah: VC(R_t) <= t would give |R_t| <= sum_{j<=t} C(d,j) (C1500). Also tested: the same after the best change of basis
in the GL orbit action (x -> M^(-1) x relabels R_t; the normal form is preserved), d = 3 only.
Additional structural test (B): is R_t closed under taking ... we record whether R_t contains a (t+1)-dimensional subspace minus 0 pattern."""
import itertools, random
import numpy as np
from r1669_step import alt
from r1675_dominance import ranks

def vc(fam, d):
    best = 0
    for k in range(1, d + 1):
        found = False
        for S in itertools.combinations(range(d), k):
            mask = sum(1 << s for s in S)
            if len({x & mask for x in fam}) == 2 ** k: found = True; break
        if found: best = k
        else: break
    return best

def main():
    rng = random.Random(1677)
    for d, mode in ((3, 'all'), (4, 20000), (5, 2000)):
        e = d * (d - 1) // 2
        cases = itertools.product(range(2 ** e), repeat=d) if mode == 'all' else ([rng.randrange(2 ** e) for _ in range(d)] for _ in range(mode))
        n = 0; viol = {t: 0 for t in range(d)}; ex = None
        for bits in cases:
            A = [alt(d, b) for b in bits]; r = ranks(A, d); n += 1
            for t in range(d):
                fam = [x for x in range(2 ** d) if r[x] <= t]
                if vc(fam, d) > t:
                    viol[t] += 1
                    if ex is None: ex = (bits, t, sorted(fam))
        print('d = %d (%s): forms %d; forms with VC(R_t) > t, per t:' % (d, mode, n), viol)
        if ex: print('   example (bits, t, R_t):', ex)

if __name__ == '__main__':
    main()
