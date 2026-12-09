"""Round 1677: for the forms where VC(R_t) > t in support coordinates, is there a change of basis x -> M x (M in GL(d, F2)) with
VC(M R_t) <= t? (A Sauer-Shelah bound in some basis is enough for |R_t| <= sum_{j<=t} C(d,j).) d = 3 all forms, d = 4 the failing sample."""
import itertools, random
import numpy as np
from r1669_step import alt
from r1675_dominance import ranks
from r1677_vc import vc
from r1672_spectrum import gl

def apply(M, x, d):
    v = np.array([(x >> i) & 1 for i in range(d)])
    w = (M @ v) % 2
    return sum(int(w[i]) << i for i in range(d))

def main():
    rng = random.Random(1677)
    for d, mode in ((3, 'all'), (4, 20000)):
        G = gl(d); e = d * (d - 1) // 2
        cases = itertools.product(range(2 ** e), repeat=d) if mode == 'all' else ([rng.randrange(2 ** e) for _ in range(d)] for _ in range(mode))
        fails = 0; rescued = 0; minvc_hist = {}
        for bits in cases:
            A = [alt(d, b) for b in bits]; r = ranks(A, d)
            for t in range(d):
                fam = [x for x in range(2 ** d) if r[x] <= t]
                if vc(fam, d) > t:
                    fails += 1
                    best = min(vc([apply(M, x, d) for x in fam], d) for M in G)
                    minvc_hist[best - t] = minvc_hist.get(best - t, 0) + 1
                    rescued += best <= t
        print('d = %d (%s): support-VC failures %d; rescued by a change of basis %d; histogram of (min over bases of VC) - t:' % (d, mode, fails, rescued), minvc_hist)

if __name__ == '__main__':
    main()
