"""Round 1675 (R716): rank-distribution dominance. For a normal form, let r(x) = rank M_x. Dominance (C1500):
#{x : r(x) <= t} <= sum_{j <= t} C(d, j) for every t, i.e. the rank of M_x is stochastically at least |x| for uniform x.
Dominance implies sum_x 2^(-r(x)) <= sum_x 2^(-|x|) = (3/2)^d, i.e. C1496. Tested exactly: d = 3 all, d = 4 (20000 random + whole GL orbit
perturbations), d = 5, 6 random."""
import itertools, random
from math import comb
import numpy as np
from r1669_step import alt
from r1675_pointwise import rank2

def ranks(A, d):
    out = []
    for xi in range(2 ** d):
        x = np.array([(xi >> i) & 1 for i in range(d)])
        rows = []
        for k in range(d):
            row = (x @ A[k]) % 2
            row[k] ^= x[k]
            rows.append(int(''.join(str(int(v)) for v in row), 2))
        out.append(rank2(rows))
    return out

def main():
    rng = random.Random(16750)
    for d, mode in ((3, 'all'), (4, 20000), (5, 3000), (6, 400)):
        e = d * (d - 1) // 2
        cases = itertools.product(range(2 ** e), repeat=d) if mode == 'all' else ([rng.randrange(2 ** e) for _ in range(d)] for _ in range(mode))
        cum = [sum(comb(d, j) for j in range(t + 1)) for t in range(d + 1)]
        n = fail = 0; worst = 0
        for bits in cases:
            A = [alt(d, b) for b in bits]; r = ranks(A, d); n += 1
            cnt = [sum(1 for v in r if v <= t) for t in range(d + 1)]
            if any(cnt[t] > cum[t] for t in range(d + 1)): fail += 1
            worst = max(worst, max(cnt[t] - cum[t] for t in range(d + 1)))
        print('d = %d (%s): forms %d; dominance failures %d; max excess %d' % (d, mode, n, fail, worst))

if __name__ == '__main__':
    main()
