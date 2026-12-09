"""Round 1685: polynomial method for C1500. For a normal form B (B(x,y) = M_x y, symmetric, B(x,x) = x), and x in R_t (rank M_x <= t),
g_x(y) = [B(x,y) = 0] is a product of at most t affine factors (1 + lambda_i(y)) over F2, i.e. a polynomial of degree <= t in y.
If the matrix N_t = ( g_x(y) )_{x, y in R_t} is invertible over F2, then |R_t| = rank N_t <= dim(polynomials of degree <= t) = sum_{j<=t} C(d,j),
which is C1500. Test: F2-rank of N_t versus |R_t|, all normal forms at d = 3, random at d = 4, 5, 6."""
import itertools, random
import numpy as np
from r1669_step import alt
from r1675_dominance import ranks

def f2rank(rows):
    basis = []
    for x in rows:
        for b in basis: x = min(x, x ^ b)
        if x:
            basis.append(x); basis.sort(reverse=True)
    return len(basis)

def Bvec(A, d, x, y):
    out = 0
    for k in range(d):
        v = ((x >> k) & 1) & ((y >> k) & 1)
        xv = np.array([(x >> i) & 1 for i in range(d)]); yv = np.array([(y >> i) & 1 for i in range(d)])
        v ^= int(xv @ A[k] @ yv) % 2
        out |= v << k
    return out

def main():
    rng = random.Random(1685)
    for d, mode in ((3, 'all'), (4, 3000), (5, 400), (6, 60)):
        e = d * (d - 1) // 2
        cases = itertools.product(range(2 ** e), repeat=d) if mode == 'all' else ([rng.randrange(2 ** e) for _ in range(d)] for _ in range(mode))
        n = 0; sing = {t: 0 for t in range(d + 1)}
        for bits in cases:
            A = [alt(d, b) for b in bits]; r = ranks(A, d); n += 1
            Bt = [[Bvec(A, d, x, y) for y in range(2 ** d)] for x in range(2 ** d)]
            for t in range(d + 1):
                R = [x for x in range(2 ** d) if r[x] <= t]
                rows = [sum((1 if Bt[x][y] == 0 else 0) << i for i, y in enumerate(R)) for x in R]
                if f2rank(rows) < len(R): sing[t] += 1
        print('d = %d (%s): forms %d; forms with N_t singular, per t:' % (d, mode, n), sing)

if __name__ == '__main__':
    main()
