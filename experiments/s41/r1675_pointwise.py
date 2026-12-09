"""Round 1675: pointwise rank bounds for C1496 in normal form. M_x z = x o z + A(x,z); S = supp x.
(P1) rank M_x >= |x| for every x (would give |Z| = sum_x 2^(d - rank M_x) <= sum_x 2^(d - |x|) = 3^d);
(P2) the principal block N_x = (M_x)[S][S] = I + K_x, K_x[k][j] = A_k(x, e_j), is invertible.
Exhaustive at d = 3 (512 forms), d = 4 (all 2^24 forms for P1 via ranks per (form, x) would be heavy: use 200000 random forms) and random d = 5, 6."""
import itertools, random
import numpy as np
from r1669_step import alt

def rank2(rows):
    basis = []
    for x in rows:
        for b in basis: x = min(x, x ^ b)
        if x: basis.append(x)
    return len(basis)

def check(A, d):
    bad1 = bad2 = 0; slack = []
    for xi in range(1, 2 ** d):
        x = [(xi >> i) & 1 for i in range(d)]
        M = np.zeros((d, d), dtype=np.int64)
        for k in range(d):
            M[k] = (np.array(x) @ A[k]) % 2
            M[k, k] ^= x[k]
        rows = [int(''.join(str(int(v)) for v in M[k]), 2) for k in range(d)]
        r = rank2(rows); s = sum(x)
        if r < s: bad1 += 1
        S = [i for i in range(d) if x[i]]
        N = M[np.ix_(S, S)]
        if rank2([int(''.join(str(int(v)) for v in N[a]), 2) for a in range(len(S))]) < len(S): bad2 += 1
    return bad1, bad2

def main():
    rng = random.Random(1675)
    for d, mode in ((3, 'all'), (4, 20000), (5, 3000), (6, 500)):
        e = d * (d - 1) // 2
        cases = itertools.product(range(2 ** e), repeat=d) if mode == 'all' else ([rng.randrange(2 ** e) for _ in range(d)] for _ in range(mode))
        n = f1 = f2 = 0
        for bits in cases:
            A = [alt(d, b) for b in bits]; b1, b2 = check(A, d); n += 1
            f1 += b1 > 0; f2 += b2 > 0
        print('d = %d (%s): forms %d; forms with some x where rank M_x < |x|: %d; forms with some singular principal block N_x: %d' % (d, mode, n, f1, f2))

if __name__ == '__main__':
    main()
