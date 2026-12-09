"""Round 1674 (R715): the diagonal lemma over other fields. Normal form over F_q: B_k(x,z) = x_k z_k + sum_{i<j} a_(k,ij) (x_i z_j + x_j z_i),
coefficients a in F_q (symmetric, zero diagonal; over F2 this is the alternating normal form). Count |Z(F_q)| = #{(x,z) in (F_q^d)^2 : B(x,z) = 0}
and compare with (2q - 1)^d (the diagonal value). F3: d = 2, 3 exhaustive; F4: d = 2 exhaustive, d = 3 random sample of 2000; F5: d = 2 exhaustive."""
import itertools, random
import numpy as np

F4MUL = np.array([[0, 0, 0, 0], [0, 1, 2, 3], [0, 2, 3, 1], [0, 3, 1, 2]], dtype=np.int64)

def field(q):
    if q == 4:
        return (lambda a, b: F4MUL[a, b]), (lambda a, b: a ^ b)
    return (lambda a, b: (a * b) % q), (lambda a, b: (a + b) % q)

def setup(q, d):
    vs = np.array(list(itertools.product(range(q), repeat=d)), dtype=np.int64)
    n = len(vs); X = np.repeat(vs, n, axis=0); Zz = np.tile(vs, (n, 1))
    mul, add = field(q)
    P = [(i, j) for i in range(d) for j in range(i + 1, d)]
    diag = [mul(X[:, k], Zz[:, k]) for k in range(d)]
    cross = [add(mul(X[:, i], Zz[:, j]), mul(X[:, j], Zz[:, i])) for i, j in P]
    return diag, cross, P, mul, add

def count(q, d, coef, pre):
    diag, cross, P, mul, add = pre
    ok = np.ones(len(diag[0]), dtype=bool)
    for k in range(d):
        v = diag[k].copy()
        for t in range(len(P)):
            c = coef[k][t]
            if c: v = add(v, mul(np.full_like(v, c), cross[t]))
        ok &= v == 0
    return int(ok.sum())

def main():
    rng = random.Random(1674)
    for q, d, mode in ((3, 2, 'all'), (3, 3, 'all'), (4, 2, 'all'), (4, 3, 2000), (5, 2, 'all')):
        pre = setup(q, d); e = d * (d - 1) // 2
        if mode == 'all': coefs = itertools.product(itertools.product(range(q), repeat=e), repeat=d)
        else: coefs = ([[rng.randrange(q) for _ in range(e)] for _ in range(d)] for _ in range(mode))
        vals = {}
        for c in coefs:
            s = count(q, d, c, pre); vals[s] = vals.get(s, 0) + 1
        bound = (2 * q - 1) ** d
        print('q = %d d = %d (%s): bound (2q-1)^d = %d, max count %d, violations %d, spectrum %s' % (q, d, mode, bound, max(vals), sum(v for s, v in vals.items() if s > bound), dict(sorted(vals.items()))))

if __name__ == '__main__':
    main()
