#!/usr/bin/env python3
"""Audit run 179: papers/subrank_complexity.tex, Section 3 (Parameterized complexity).
Standard library only.  Usage: python3 audit_subrank_paper_sec3.py [t1|t2|t3|t4|w1|all]

t1  witness description (paragraph before prop:fpt), F_2, format 3x3x3, r = 2:
    for ALL (A_1, A_2) the criterion 'diagonal vectors independent modulo W' is compared
    with brute force over A_3; also codimension count of prop:fpt:
    #{A_1 : (A_1, A_2*, A_3*) witness} = 2^(r n_1 - r rank M_1).
t2  lem:proj over F_2, r = 2, d = 3 (mu = 4): (a) format 3x3x6: every witness (A_1, A_2)
    survives restriction to some 4 third-factor coordinates; (b) format 5x3x5: Q >= 2 iff
    some coordinate subtensor of format 4x3x4 has Q >= 2 (exact, all (A_1, A_2)).
t3  thm:fptR, deterministic projections: det(V_t[[rho],:] B) as an exact polynomial in t:
    lowest term = +-det B[S*,:] t^w(S*), S* the greedy basis; degree bound; a good t in 0..D.
t4  prop:thr2 over R: criterion on L against sampled f_{A,B}; the case L = 0.
w1  prop:W1: Q(S_G) >= alpha(G) restriction is <alpha>, and m(S_G) = alpha(G), small graphs.
"""
import sys, random, itertools
from fractions import Fraction
random.seed(179)
par = lambda x: bin(x).count('1') & 1

# ---------- F_2 helpers, 3-tensors as T[i][j] = bitmask over the third index
def vecs(T, a, b):
    """a, b: lists of 2 row bitmasks; returns v[i][j] = T(a_i, b_j, .)"""
    n1, n2 = len(T), len(T[0])
    v = [[0, 0], [0, 0]]
    for i in range(2):
        for j in range(2):
            x = 0
            for p in range(n1):
                if a[i] >> p & 1:
                    for q in range(n2):
                        if b[j] >> q & 1:
                            x ^= T[p][q]
            v[i][j] = x
    return v
def crit(v):
    W = {0, v[0][1], v[1][0], v[0][1] ^ v[1][0]}
    return v[0][0] not in W and v[1][1] not in W and (v[0][0] ^ v[1][1]) not in W
def brute_A3(v, n3):
    ok1 = any(par(c & v[0][0]) == 1 and not par(c & v[0][1]) and not par(c & v[1][0]) and not par(c & v[1][1]) for c in range(1 << n3))
    ok2 = any(par(c & v[1][1]) == 1 and not par(c & v[0][1]) and not par(c & v[1][0]) and not par(c & v[0][0]) for c in range(1 << n3))
    return ok1 and ok2
def randT(n1, n2, n3, dens):
    return [[sum((random.random() < dens) << k for k in range(n3)) for _ in range(n2)] for _ in range(n1)]
def rank2(rows):
    rows = list(rows); r = 0
    while rows:
        x = rows.pop()
        if x:
            r += 1; lb = x & -x
            rows = [y ^ x if y & lb else y for y in rows]
    return r
def q2(T, n1, n2):
    for a1 in range(1, 1 << n1):
        for a2 in range(a1 + 1, 1 << n1):
            for b1 in range(1, 1 << n2):
                for b2 in range(1, 1 << n2):
                    if b1 != b2 and crit(vecs(T, [a1, a2], [b1, b2])):
                        return (a1, a2, b1, b2)
    return None

def t1():
    cnt = wit = 0
    for trial in range(40):
        T = randT(3, 3, 3, random.choice([0.3, 0.5, 0.7]))
        ws = []
        for a1 in range(8):
            for a2 in range(8):
                for b1 in range(8):
                    for b2 in range(8):
                        v = vecs(T, [a1, a2], [b1, b2])
                        c = crit(v); assert c == brute_A3(v, 3); cnt += 1
                        if c: ws.append((a1, a2, b1, b2))
        wit += len(ws)
        # codimension count: fix (A_2*, A_3*) from a witness, count A_1
        for (a1, a2, b1, b2) in ws[:3]:
            v = vecs(T, [a1, a2], [b1, b2])
            cs = [[c for c in range(8) if par(c & v[k][k]) and not par(c & v[1-k][1-k]) and not par(c & v[0][1]) and not par(c & v[1][0])] for k in range(2)]
            c1, c2 = cs[0][0], cs[1][0]
            # M_1: n_1 x r^2 flattening of (I x A_2* x A_3*) T ; row p, column (j,k)
            M = []
            for p in range(3):
                row = 0
                for j, b in enumerate([b1, b2]):
                    x = 0
                    for q in range(3):
                        if b >> q & 1: x ^= T[p][q]
                    for k, c in enumerate([c1, c2]):
                        row |= par(x & c) << (2 * j + k)
                M.append(row)
            rk = rank2(M)
            target = [1 << 0, 1 << 3]            # row i of U_r: e_(i,i)
            n = 0
            for x1 in range(8):
                for x2 in range(8):
                    ok = True
                    for i, x in enumerate([x1, x2]):
                        s = 0
                        for p in range(3):
                            if x >> p & 1: s ^= M[p]
                        ok &= (s == target[i])
                    n += ok
            assert n == 2 ** (2 * 3 - 2 * rk), (n, rk)
    print('t1 OK: criterion == brute force on', cnt, 'pairs (A_1,A_2);', wit, 'witness pairs; codimension count exact')

def t2():
    # (a) every witness survives on some 4 coordinates of the third factor
    na = nb = 0; need = {2: 0, 3: 0, 4: 0}
    subsets = {k: [sum(1 << i for i in S) for S in itertools.combinations(range(6), k)] for k in (2, 3, 4)}
    for trial in range(60):
        T = randT(3, 3, 6, random.choice([0.2, 0.35, 0.5]))
        for a1 in range(1, 8):
            for a2 in range(a1 + 1, 8):
                for b1 in range(1, 8):
                    for b2 in range(1, 8):
                        v = vecs(T, [a1, a2], [b1, b2])
                        if crit(v):
                            na += 1
                            for k in (2, 3, 4):
                                if any(crit([[v[0][0] & S, v[0][1] & S], [v[1][0] & S, v[1][1] & S]]) for S in subsets[k]):
                                    need[k] += 1; break
                            else:
                                raise AssertionError('witness lost on every 4-subset')
    print('t2a OK:', na, 'witness pairs on 3x3x6; smallest surviving coordinate set has size', need)
    # (b) exact equivalence on 5x3x5 with subtensors 4x3x4
    pos = neg = 0
    for trial in range(150):
        T = randT(5, 3, 5, random.choice([0.03, 0.05, 0.08, 0.12]))
        full = q2(T, 5, 3) is not None
        sub = False
        for R in itertools.combinations(range(5), 4):
            for S in itertools.combinations(range(5), 4):
                m = sum(1 << s for s in S)
                Ts = [[T[p][q] & m for q in range(3)] for p in R]
                if q2(Ts, 4, 3) is not None: sub = True; break
            if sub: break
        assert full == sub, (T, full, sub)
        pos += full; neg += not full
    print('t2b OK: 5x3x5, Q>=2 iff some 4x3x4 coordinate subtensor has Q>=2;', pos, 'positive,', neg, 'negative tensors')

# ---------- t3: exact polynomials in t (dict exponent -> int)
def padd(p, q, s=1):
    r = dict(p)
    for e, c in q.items():
        r[e] = r.get(e, 0) + s * c
        if r[e] == 0: del r[e]
    return r
def pmul(p, q):
    r = {}
    for e1, c1 in p.items():
        for e2, c2 in q.items():
            r[e1 + e2] = r.get(e1 + e2, 0) + c1 * c2
    return {e: c for e, c in r.items() if c}
def sgn(perm):
    s = 1
    for i in range(len(perm)):
        for j in range(i + 1, len(perm)):
            if perm[i] > perm[j]: s = -s
    return s
def pdet(M):
    n = len(M); tot = {}
    for perm in itertools.permutations(range(n)):
        term = {0: sgn(perm)}
        for i in range(n): term = pmul(term, M[i][perm[i]])
        tot = padd(tot, term)
    return tot
def idet(M):
    return pdet([[{0: x} if x else {} for x in row] for row in M]).get(0, 0)
def t3():
    n_cases = 0; worst = 0
    for trial in range(400):
        n = random.randint(3, 7); rho = random.randint(1, min(3, n))
        while True:
            B = [[random.randint(-2, 2) for _ in range(rho)] for _ in range(n)]
            for i in range(n):                      # zero rows and repeated rows: greedy basis not {1..rho}
                u = random.random()
                if u < 0.3: B[i] = [0] * rho
                elif u < 0.5 and i: B[i] = list(B[random.randrange(i)])
            bases = [S for S in itertools.combinations(range(n), rho) if idet([B[s] for s in S])]
            if bases: break
        # greedy basis: lexicographically first
        Sg = min(bases)
        assert all(all(Sg[j] <= S[j] for j in range(rho)) for S in bases)      # componentwise smallest
        w = lambda S: sum((rho - j) * S[j] for j in range(rho))                # (rho-j+1)(s_j-1), 0-based
        assert all(w(S) > w(Sg) for S in bases if S != Sg)
        # P(t) = det(V_t[[rho],:] B),  V_t[i][j] = t^(i*(j-1)), i = 1..rho, j = 1..n
        M = [[{} for _ in range(rho)] for _ in range(rho)]
        for i in range(rho):
            for c in range(rho):
                for j in range(n):
                    if B[j][c]: M[i][c] = padd(M[i][c], {(i + 1) * j: B[j][c]})
        P = pdet(M)
        assert P, 'zero polynomial'
        lo = min(P); assert lo == w(Sg) and abs(P[lo]) == abs(idet([B[s] for s in Sg])), (lo, w(Sg))
        D = (n - 1) * rho * (rho + 1) // 2
        assert max(P) <= D
        bad = sum(1 for t in range(D + 1) if sum(c * t ** e for e, c in P.items()) == 0)
        assert bad <= D; worst = max(worst, bad); n_cases += 1
    print('t3 OK:', n_cases, 'matrices B; lowest term = +-det B[S*] t^w(S*); degree <= (n-1)rho(rho+1)/2; max number of bad t in 0..D:', worst)

# ---------- t4: prop:thr2 over R (exact rational arithmetic), 3-tensors n1 x n2 x 3
def qform_minor(T, i1, i2, j1, j2, n3):
    """minor of T(c) on rows i1,i2, columns j1,j2 as a symmetric matrix of a quadratic form in c (Fractions)"""
    Q = [[Fraction(0)] * n3 for _ in range(n3)]
    for k in range(n3):
        for l in range(n3):
            Q[k][l] += Fraction(T[i1][j1][k] * T[i2][j2][l] - T[i1][j2][k] * T[i2][j1][l])
    return [[(Q[k][l] + Q[l][k]) / 2 for l in range(n3)] for k in range(n3)]
def frank(rows):
    rows = [list(r) for r in rows]; r = 0
    ncol = len(rows[0]) if rows else 0
    for c in range(ncol):
        piv = next((i for i in range(r, len(rows)) if rows[i][c] != 0), None)
        if piv is None: continue
        rows[r], rows[piv] = rows[piv], rows[r]
        for i in range(len(rows)):
            if i != r and rows[i][c] != 0:
                f = rows[i][c] / rows[r][c]
                rows[i] = [x - f * y for x, y in zip(rows[i], rows[r])]
        r += 1
    return r
def fdet(M):
    n = len(M)
    if n == 0: return Fraction(1)
    return sum(sgn(p) * eval_prod(M, p) for p in itertools.permutations(range(n)))
def eval_prod(M, p):
    x = Fraction(1)
    for i in range(len(M)): x *= M[i][p[i]]
    return x
def semidef_sign(Q):
    """+1 if PSD, -1 if NSD, 0 if both (zero), None if indefinite; via all principal minors"""
    n = len(Q)
    def psd(Q):
        return all(fdet([[Q[i][j] for j in S] for i in S]) >= 0 for k in range(1, n + 1) for S in itertools.combinations(range(n), k))
    p, m = psd(Q), psd([[-x for x in r] for r in Q])
    if p and m: return 0
    if p: return 1
    if m: return -1
    return None
def t4():
    n3 = 3; stats = {'dim0': 0, 'dim1semi': 0, 'dim1indef': 0, 'dim>=2': 0}; found = 0
    for trial in range(300):
        n1, n2 = random.choice([(2, 2), (2, 3), (3, 3)])
        mode = random.random()
        if mode < 0.25:      # rank-one-ish third factor: T = M (x) c0  -> L spanned by squares or 0
            M = [[random.randint(-1, 1) for _ in range(n2)] for _ in range(n1)]
            c0 = [random.randint(-1, 1) for _ in range(n3)]
            T = [[[M[i][j] * c0[k] for k in range(n3)] for j in range(n2)] for i in range(n1)]
        elif mode < 0.5:     # algebra C padded: definite line
            T = [[[0] * n3 for _ in range(n2)] for _ in range(n1)]
            T[0][0][0] = 1; T[1][1][0] = -1; T[0][1][1] = 1; T[1][0][1] = 1
            if random.random() < 0.5: T[0][0][0], T[1][1][0] = 1, 1          # then indefinite: c1^2 - c2^2
        else:
            T = [[[random.choice([0, 0, 1, -1]) for k in range(n3)] for j in range(n2)] for i in range(n1)]
        forms = [qform_minor(T, i1, i2, j1, j2, n3) for i1, i2 in itertools.combinations(range(n1), 2) for j1, j2 in itertools.combinations(range(n2), 2)]
        dim = frank([[Q[k][l] for k in range(n3) for l in range(n3)] for Q in forms])
        if dim == 0: key, critv = 'dim0', False
        elif dim == 1:
            Q = next(Q for Q in forms if any(any(r) for r in Q))
            ind = semidef_sign(Q) is None
            key, critv = ('dim1indef' if ind else 'dim1semi'), ind
        else: key, critv = 'dim>=2', True
        stats[key] += 1
        # sampled f_{A,B} = sum_{I,J} det A[:,I] det B[:,J] minor_{I,J}
        hit = False
        for s in range(400):
            A = [[random.randint(-2, 2) for _ in range(n1)] for _ in range(2)]
            B = [[random.randint(-2, 2) for _ in range(n2)] for _ in range(2)]
            f = [[Fraction(0)] * n3 for _ in range(n3)]
            idx = 0
            for i1, i2 in itertools.combinations(range(n1), 2):
                da = A[0][i1] * A[1][i2] - A[0][i2] * A[1][i1]
                for j1, j2 in itertools.combinations(range(n2), 2):
                    db = B[0][j1] * B[1][j2] - B[0][j2] * B[1][j1]
                    Q = forms[idx]; idx += 1
                    if da * db:
                        for k in range(n3):
                            for l in range(n3): f[k][l] += da * db * Q[k][l]
            if semidef_sign(f) is None: hit = True; break
        assert hit == critv, (T, dim, critv, hit)
        found += hit
    print('t4 OK: criterion (dim L >= 2, or dim L = 1 with an indefinite generator) == existence of an indefinite sampled f_{A,B} on 300 tensors;', stats, '; witnesses', found)
    print('   L = 0 example: T = e1 x e1 x e1: all minors are the zero form, Q_R = 1; "multiples of one indefinite form" holds literally -> wording MINOR')

# ---------- w1: prop:W1 on small graphs
def w1():
    cnt = 0
    for trial in range(200):
        n = random.randint(3, 6)
        E = [e for e in itertools.combinations(range(1, n + 1), 2) if random.random() < 0.45]
        if len(E) < 2: continue
        m = len(E)
        a = lambda l, v: 0 if v in E[l] else v
        supp = {v: tuple(a(l, v) for l in range(m)) for v in range(1, n + 1)}
        # m(S_G): largest set pairwise distinct in each of the first m coordinates; alpha(G)
        def distinct(S): return all(supp[u][l] != supp[v][l] for u, v in itertools.combinations(S, 2) for l in range(m))
        def indep(S): return all(tuple(sorted(p)) not in E for p in itertools.combinations(S, 2))
        mm = max(len(S) for k in range(n + 1) for S in itertools.combinations(range(1, n + 1), k) if distinct(S))
        al, I = max((len(S), S) for k in range(n + 1) for S in itertools.combinations(range(1, n + 1), k) if indep(S))
        assert mm == al
        # restriction: A_l sends e_{a_l(v)} -> e_{pos(v)} for v in I, else 0; C sends e_v -> e_pos(v)
        pos = {v: i for i, v in enumerate(I)}
        maps = [{a(l, v): pos[v] for v in I} for l in range(m)]
        assert all(len(mp) == len(I) for mp in maps)
        out = {}
        for v in range(1, n + 1):
            if v not in pos: continue
            img = [maps[l].get(supp[v][l]) for l in range(m)]
            if None in img: continue
            key = tuple(img) + (pos[v],); out[key] = out.get(key, 0) + 1
        # other vertices are killed by C; entries of the restriction:
        assert out == {tuple([i] * (m + 1)): 1 for i in range(len(I))}, out
        cnt += 1
    print('w1 OK:', cnt, 'graphs: m(S_G) = alpha(G) and the restriction to an independent set is the unit tensor')

if __name__ == '__main__':
    which = sys.argv[1] if len(sys.argv) > 1 else 'all'
    for name, fn in [('w1', w1), ('t1', t1), ('t3', t3), ('t4', t4), ('t2', t2)]:
        if which in (name, 'all'): fn()
