# Round 1087: span criterion for Q_F(T) >= 2 and explicit rational witnesses.
# T[i][j][k] with dims (n1, n2, n3). Role assignment: factor 'a' (x, y), factor 'b' (rows b1, b2), factor 'c' (c1, c2).
# Criterion G_b: for generic x in F^{n_a}, c in F^{n_c}: dim( T(x, ., F^{n_c}) + T(F^{n_a}, ., c) ) >= 3 in F^{n_b}.
# Construction: v = T(x,.,c2) ; p = T(x,.,c1) ; q = T(y,.,c2) with p, q, v independent; b1, b2 in v^perp with
# <b1 ^ b2, p ^ q> != 0. Then the 2x2x2 restriction (rows x, y ; b1, b2 ; c1, c2) has hyperdeterminant P^2 != 0.
import random, itertools
from fractions import Fraction
from itertools import permutations
def perm_tensor(T, order):
    dims = [len(T), len(T[0]), len(T[0][0])]
    nd = [dims[o] for o in order]
    out = [[[0]*nd[2] for _ in range(nd[1])] for _ in range(nd[0])]
    for i in range(dims[0]):
        for j in range(dims[1]):
            for k in range(dims[2]):
                idx = [i, j, k]; out[idx[order[0]]][idx[order[1]]][idx[order[2]]] = T[i][j][k]
    return out
def contract_a(T, x):   # matrix n_b x n_c
    return [[sum(x[i]*T[i][j][k] for i in range(len(T))) for k in range(len(T[0][0]))] for j in range(len(T[0]))]
def matvec(M, v): return [sum(M[j][k]*v[k] for k in range(len(v))) for j in range(len(M))]
def rank(vecs):
    rows = [list(map(Fraction, v)) for v in vecs]; r = 0; ncol = len(rows[0]) if rows else 0
    for col in range(ncol):
        piv = next((i for i in range(r, len(rows)) if rows[i][col] != 0), None)
        if piv is None: continue
        rows[r], rows[piv] = rows[piv], rows[r]
        for i in range(len(rows)):
            if i != r and rows[i][col] != 0:
                f = rows[i][col] / rows[r][col]; rows[i] = [a - f*b for a, b in zip(rows[i], rows[r])]
        r += 1
    return r
def G_dim(T, rng, trials=5):
    na, nb, nc = len(T), len(T[0]), len(T[0][0]); best = 0
    for _ in range(trials):
        x = [rng.randint(-5, 5) for _ in range(na)]; c = [rng.randint(-5, 5) for _ in range(nc)]
        Mx = contract_a(T, x)
        img1 = [[Mx[j][k] for j in range(nb)] for k in range(nc)]
        img2 = [[sum(T[i][j][k]*c[k] for k in range(nc)) for j in range(nb)] for i in range(na)]
        best = max(best, rank(img1 + img2))
    return best
def hyperdet(t):
    a = lambda i, j, k: t[i][j][k]
    return (a(0,0,0)**2*a(1,1,1)**2 + a(0,0,1)**2*a(1,1,0)**2 + a(0,1,0)**2*a(1,0,1)**2 + a(1,0,0)**2*a(0,1,1)**2
            - 2*(a(0,0,0)*a(0,0,1)*a(1,1,0)*a(1,1,1) + a(0,0,0)*a(0,1,0)*a(1,0,1)*a(1,1,1) + a(0,0,0)*a(1,0,0)*a(0,1,1)*a(1,1,1)
                 + a(0,0,1)*a(0,1,0)*a(1,0,1)*a(1,1,0) + a(0,0,1)*a(1,0,0)*a(0,1,1)*a(1,1,0) + a(0,1,0)*a(1,0,0)*a(0,1,1)*a(1,0,1))
            + 4*(a(0,0,0)*a(0,1,1)*a(1,0,1)*a(1,1,0) + a(0,0,1)*a(0,1,0)*a(1,0,0)*a(1,1,1)))
def witness(T, rng, tries=200):
    na, nb, nc = len(T), len(T[0]), len(T[0][0])
    for _ in range(tries):
        x, y = ([rng.randint(-3, 3) for _ in range(na)] for _ in range(2))
        c1, c2 = ([rng.randint(-3, 3) for _ in range(nc)] for _ in range(2))
        v = matvec(contract_a(T, x), c2); p = matvec(contract_a(T, x), c1); q = matvec(contract_a(T, y), c2)
        if rank([v, p, q]) < 3: continue
        # b1, b2 in v^perp: random integer vectors projected to v^perp: b -> (v.v) b - (b.v) v
        vv = sum(t*t for t in v)
        for _ in range(20):
            b1, b2 = ([rng.randint(-3, 3) for _ in range(nb)] for _ in range(2))
            b1 = [vv*b - sum(s*t for s, t in zip(b1, v))*t2 for b, t2 in zip(b1, v)] if vv else b1
            b2 = [vv*b - sum(s*t for s, t in zip(b2, v))*t2 for b, t2 in zip(b2, v)] if vv else b2
            P = sum(s*t for s, t in zip(b1, p))*sum(s*t for s, t in zip(b2, q)) - sum(s*t for s, t in zip(b2, p))*sum(s*t for s, t in zip(b1, q))
            if P == 0: continue
            A = [x, y]; B = [b1, b2]; C = [c1, c2]
            Tr = [[[sum(A[a][i]*B[b][j]*C[c][k]*T[i][j][k] for i in range(na) for j in range(nb) for k in range(nc))
                    for c in range(2)] for b in range(2)] for a in range(2)]
            D = hyperdet(Tr)
            return P, D
    return None
def mult_tensor(c0, c1, c2):
    def red(p):
        p = p[:] + [0]*(5 - len(p))
        for d in range(4, 2, -1):
            a = p[d]; p[d] = 0; p[d-3] -= a*c0; p[d-2] -= a*c1; p[d-1] -= a*c2
        return p[:3]
    T = [[[0]*3 for _ in range(3)] for _ in range(3)]
    for i in range(3):
        for j in range(3):
            pr = [0]*5; pr[i+j] = 1; r = red(pr)
            for k in range(3): T[i][j][k] = r[k]
    return T
rng = random.Random(7)
examples = {
  "Q(cbrt2)": mult_tensor(-2, 0, 0), "cyclic cubic": mult_tensor(1, -3, 0), "Q(sqrt2) x Q": mult_tensor(0, -2, 0),
  "Q(sqrt2) 2x2x2": [[[1,0],[0,2]],[[0,1],[1,0]]],
  "random 3x2x2": [[[rng.randint(-3,3) for _ in range(2)] for _ in range(2)] for _ in range(3)],
  "Q(sqrt2) slices + identity-free extra slice 3x2x2": [[[1,0],[0,2]],[[0,1],[1,0]],[[0,1],[0,0]]],
}
for name, T in examples.items():
    dims = (len(T), len(T[0]), len(T[0][0])); results = []
    for order in set(permutations(range(3))):
        Tp = perm_tensor(T, order) if order != (0,1,2) else T
        g = G_dim(Tp, rng); w = witness(Tp, rng) if g >= 3 else None
        results.append((order, g, w))
    ok = [r for r in results if r[2]]
    print(f"{name} {dims}: max generic span dim {max(r[1] for r in results)}; witness: {ok[0] if ok else None}")
    for (order, g, w) in ok[:1]:
        P, D = w; print(f"   check: Det = {D}, P^2 = {P*P}, equal: {D == P*P}")
