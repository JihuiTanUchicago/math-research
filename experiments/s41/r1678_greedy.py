"""Round 1678: canonical basis for C1501. GREEDY basis: order x != 0 by (rank M_x, integer value), add x if independent of the
previous ones; express every vector in this basis (coordinates c(x)); test VC({c(x) : x in R_t}) <= t for all t simultaneously.
Also variant GREEDY-REV (ties broken by decreasing integer value). d = 3 all, d = 4 (20000), d = 5 (2000) random."""
import itertools, random
import numpy as np
from r1669_step import alt
from r1675_dominance import ranks
from r1677_vc import vc

def greedy_basis(r, d, rev=False):
    order = sorted(range(1, 2 ** d), key=lambda x: (r[x], -x if rev else x))
    basis = []; red = []
    for x in order:
        y = x
        for b in red: y = min(y, y ^ b)
        if y: basis.append(x); red.append(y)
        if len(basis) == d: break
    return basis

def coords(basis, d):
    table = {}
    for c in range(2 ** d):
        v = 0
        for i in range(d):
            if c >> i & 1: v ^= basis[i]
        table[v] = c
    return table

def main():
    rng = random.Random(1678)
    for d, mode in ((3, 'all'), (4, 20000), (5, 2000)):
        e = d * (d - 1) // 2
        cases = itertools.product(range(2 ** e), repeat=d) if mode == 'all' else ([rng.randrange(2 ** e) for _ in range(d)] for _ in range(mode))
        n = 0; fail = {'greedy': 0, 'greedy-rev': 0, 'identity': 0}
        for bits in cases:
            A = [alt(d, b) for b in bits]; r = ranks(A, d); n += 1
            for name in fail:
                if name == 'identity': tab = {x: x for x in range(2 ** d)}
                else: tab = coords(greedy_basis(r, d, rev=(name == 'greedy-rev')), d)
                bad = False
                for t in range(d):
                    fam = [tab[x] for x in range(2 ** d) if r[x] <= t]
                    if vc(fam, d) > t: bad = True; break
                fail[name] += bad
        print('d = %d (%s): forms %d; forms where some t has VC > t:' % (d, mode, n), fail)

if __name__ == '__main__':
    main()
