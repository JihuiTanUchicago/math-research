#!/usr/bin/env python3
"""Second AI audit, run 337 (2026-12-21), pass 2 of papers/subrank_complexity.tex Section 3.
Standard library only.  Written from the statements of the paper.
e1: prop:fpt, the small-bias inequality |Pr_D[Mx = b] - q^(-c)| <= eps with the characters
    omega^(Tr(a.x)), over F_3 (l = 3) and over F_4 (l = 2, p = 2, trace F_4 -> F_2): exact bias of random
    multisets D, ALL consistent systems of every rank.
e2: prop:thr2 in exact arithmetic.  For integer tensors n1 x n2 x n3 (n1, n2, n3 in {2, 3}) the forms f_{A,B} are
    exactly sum_{I,J} p_I q_J minor_{IJ} with p, q arbitrary (every vector of wedge^2 R^3 is decomposable), so
    Q_R >= 2 iff some such combination is indefinite.  Criterion of the paper (dim L >= 2, or L a line with an
    indefinite generator) against an exact search for an indefinite combination with p, q in a box.
Usage: python3 audit_subrank_paper_sec3_pass2.py     (about 40 s)"""
import cmath, itertools, random, sys
from fractions import Fraction
random.seed(337)

# ---------------- e1 ----------------
def f4mul(a, b):
    r = 0
    for i in range(2):
        if b >> i & 1: r ^= a << i
    if r & 4: r ^= 7
    return r
def rank_fq(rows, q, mul, add, inv, ncol):
    rows = [list(r) for r in rows]; rk = 0
    for c in range(ncol):
        piv = next((i for i in range(rk, len(rows)) if rows[i][c]), None)
        if piv is None: continue
        rows[rk], rows[piv] = rows[piv], rows[rk]
        s = inv(rows[rk][c]); rows[rk] = [mul(s, x) for x in rows[rk]]
        for i in range(len(rows)):
            if i != rk and rows[i][c]:
                f = rows[i][c]; rows[i] = [add(x, mul(f, y), True) for x, y in zip(rows[i], rows[rk])]
        rk += 1
    return rk
def e1():
    worst = 0.0; nsys = 0
    for q in (3, 4):
        if q == 3:
            l = 3; mul = lambda a, b: a * b % 3; add = lambda a, b, sub=False: (a - b) % 3 if sub else (a + b) % 3
            inv = lambda a: a; tr = lambda a: a; p = 3
        else:
            l = 2; mul = f4mul; add = lambda a, b, sub=False: a ^ b
            inv = lambda a: {1: 1, 2: 3, 3: 2}[a]; tr = lambda a: (a ^ f4mul(a, a)) & 1; p = 2
        om = cmath.exp(2j * cmath.pi / p)
        pts = list(itertools.product(range(q), repeat=l))
        dot = lambda a, x: __import__('functools').reduce(lambda s, t: add(s, t), (mul(u, v) for u, v in zip(a, x)), 0)
        for trial in range(12):
            D = [random.choice(pts) for _ in range(random.choice((9, 16, 40)))]
            if trial % 3 == 0: D = [x for x in pts if random.random() < 0.7]   # nearly uniform: small bias
            eps = max(abs(sum(om ** tr(dot(a, x)) for x in D)) / len(D) for a in pts if any(a))
            for nrows in (1, 2):
                for M in itertools.product(pts, repeat=nrows):
                    c = rank_fq(M, q, mul, add, inv, l)
                    if c == 0: continue
                    images = {}
                    for x in D:
                        b = tuple(dot(r, x) for r in M); images[b] = images.get(b, 0) + 1
                    consistent = {tuple(dot(r, x) for r in M) for x in pts}
                    for b in consistent:
                        dev = abs(images.get(b, 0) / len(D) - q ** (-c)); nsys += 1
                        if dev > eps * (1 - q ** (-c)) + 1e-12: print("e1 FAIL", q, M, b, dev, eps); sys.exit(1)
                        if eps > 0: worst = max(worst, dev / eps)
    print(f"e1 OK: {nsys} consistent systems over F_3^3 and F_4^2 (24 multisets D): |Pr_D[Mx=b] - q^-c| <= (1 - q^-c) eps; largest ratio deviation / eps = {worst:.3f}")

# ---------------- e2 ----------------
def minors_forms(T, n1, n2, n3):
    """dict (I, J) -> quadratic form in c as a symmetric coefficient dict {(k,l): coeff}, k <= l"""
    out = {}
    for I in itertools.combinations(range(n1), 2):
        for J in itertools.combinations(range(n2), 2):
            f = [0] * (n3 * n3)
            for k in range(n3):
                for l in range(n3):
                    f[k * n3 + l] += T[I[0]][J[0]][k] * T[I[1]][J[1]][l] - T[I[0]][J[1]][k] * T[I[1]][J[0]][l]
            out[(I, J)] = tuple(f[k * n3 + l] + f[l * n3 + k] for k in range(n3) for l in range(n3))  # 2 * Gram
    return out
def rank_q(vs):
    rows = [[Fraction(x) for x in v] for v in vs]; rk = 0
    for c in range(len(rows[0]) if rows else 0):
        piv = next((i for i in range(rk, len(rows)) if rows[i][c]), None)
        if piv is None: continue
        rows[rk], rows[piv] = rows[piv], rows[rk]
        for i in range(len(rows)):
            if i != rk and rows[i][c]:
                f = rows[i][c] / rows[rk][c]; rows[i] = [x - f * y for x, y in zip(rows[i], rows[rk])]
        rk += 1
    return rk
def sign_type(G, n):
    """G = 2 * Gram, integer symmetric n x n flattened.  Returns 'indef', 'semi' (or zero)."""
    def det(idx):
        m = [[G[i * n + j] for j in idx] for i in idx]
        if len(idx) == 1: return m[0][0]
        if len(idx) == 2: return m[0][0] * m[1][1] - m[0][1] * m[1][0]
        return (m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1]) - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
                + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0]))
    def psd(sgn):
        for k in range(1, n + 1):
            for idx in itertools.combinations(range(n), k):
                if det(idx) * (sgn ** k) < 0: return False
        return True
    return 'semi' if (psd(1) or psd(-1)) else 'indef'
def e2():
    stats = {'dim0': 0, 'line semi': 0, 'line indef': 0, 'dim>=2': 0, 'dim>=2, all coordinate minors semidefinite': 0}
    box = [v for v in itertools.product(range(-2, 3), repeat=3) if any(v)]
    cnt = 0
    for trial in range(4000):
        n1, n2, n3 = random.choice((2, 3)), random.choice((2, 3)), random.choice((2, 3))
        dens = random.choice((0.25, 0.4, 0.7))
        T = [[[random.choice((-1, 1)) if random.random() < dens else 0 for _ in range(n3)] for _ in range(n2)] for _ in range(n1)]
        if trial % 7 == 0:   # slices spanned by one or two rank-one matrices and a commuting-type family: small L
            u = [random.randint(-1, 1) for _ in range(n1)]; v = [random.randint(-1, 1) for _ in range(n2)]
            T = [[[T[a][b][k] if k == 0 else u[a] * v[b] * random.choice((1, 1, 2)) for k in range(n3)] for b in range(n2)] for a in range(n1)]
        mf = minors_forms(T, n1, n2, n3); forms = list(mf.values())
        d = rank_q(forms)
        types = [sign_type(f, n3) for f in forms]
        if d == 0: key = 'dim0'; crit = False
        elif d == 1:
            g = next(f for f in forms if any(f)); crit = sign_type(g, n3) == 'indef'; key = 'line indef' if crit else 'line semi'
        else:
            crit = True; key = 'dim>=2'
            if all(t == 'semi' for t in types): stats['dim>=2, all coordinate minors semidefinite'] += 1
        stats[key] += 1
        # exact search: p in wedge^2 R^n1, q in wedge^2 R^n2 (coordinates indexed by the pairs I, J)
        Is = list(itertools.combinations(range(n1), 2)); Js = list(itertools.combinations(range(n2), 2))
        found = False
        for p in ([(1,)] if n1 == 2 else box):
            if found: break
            # g_J = sum_I p_I minor_IJ
            gJ = [tuple(sum(p[i] * mf[(I, J)][t] for i, I in enumerate(Is)) for t in range(n3 * n3)) for J in Js]
            for q in ([(1,)] if n2 == 2 else box):
                f = tuple(sum(q[j] * gJ[j][t] for j in range(len(Js))) for t in range(n3 * n3))
                if sign_type(f, n3) == 'indef': found = True; break
        if found != crit:
            print("e2 FAIL", T, d, crit, found); sys.exit(1)
        cnt += 1
    print(f"e2 OK: {cnt} integer tensors, criterion of prop:thr2 == existence of an indefinite combination sum p_I q_J minor_IJ with p, q in [-2,2]^3 (exact signs); {stats}")
if __name__ == "__main__":
    e1(); e2(); print("ALL OK")
