#!/usr/bin/env python3
"""Audit run 186: proofs/STATUS_ROUTE_B_CLAUDE.md rounds 780 to 790 (R179 to R183).
Standard library only (the repository implementations need sympy, which is not installed here).

Part A. Exhaustive search over F_3 on the recorded pattern dumps: all points with exactly the zero pattern, all N_p
        nonzero, D_p = M_p + N_p M_q (p in K) and M_g (g outside the circuit) diagonal, SDR entries nonzero; and how
        many of them have linearly independent diagonals. (For each c and N the system is linear in b.)
Part B. Independent implementation of the R181 propagator with integer polynomial arithmetic and NO division:
        v m + rest = 0 is used as v = -rest/m by cross-multiplication. It reports the integer coefficient of every
        pivot monomial and of the closing monomial, and is run again with coefficients reduced mod 2 and mod 3.
        (The repository code flags any one-term equation as a contradiction without recording its coefficient;
        a closing monomial 2m would be no contradiction in characteristic 2.)
Part C. R179 hand derivation on r778_dump_4_181_1 and R180 on r783_dump_4_191_1: the identities of the text are
        checked on random rational points of the solution families (exact arithmetic).
Usage: python3 audits/scripts/audit_routeB_r780_790.py        (about one minute)
"""
import pickle, itertools, os, sys, time, random
from fractions import Fraction as Fr
S22 = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'experiments', 's22')
def load(name):
    t = pickle.load(open(os.path.join(S22, name + '.pkl'), 'rb'))
    H, q, circ, pat, sdr, r = t[:6]
    if len(t) > 6: others = dict(t[6])
    else:   # dumps of round 773: the non-circuit group takes the unused diagonal index (as in r783_subst.py)
        others = {g: [i for i in range(r) if i not in set(sdr.values())][0] for g in set(x[0] for x in H) if g != q and g not in circ}
    return sorted(H), q, list(circ), pat, dict(sdr), r, others

# ------------------------------------------------------------------ Part A
def nullspace(rows, n, p):
    rows = [r[:] for r in rows]; piv = []; rk = 0
    for c in range(n):
        s = next((i for i in range(rk, len(rows)) if rows[i][c] % p), None)
        if s is None: continue
        rows[rk], rows[s] = rows[s], rows[rk]
        inv = pow(rows[rk][c], p - 2, p); rows[rk] = [x * inv % p for x in rows[rk]]
        for i in range(len(rows)):
            if i != rk and rows[i][c] % p:
                f = rows[i][c]; rows[i] = [(x - f * y) % p for x, y in zip(rows[i], rows[rk])]
        piv.append(c); rk += 1
    free = [c for c in range(n) if c not in piv]; basis = []
    for f in free:
        v = [0] * n; v[f] = 1
        for i, c in enumerate(piv): v[c] = (-rows[i][f]) % p
        basis.append(v)
    return basis
def searchA(name, p=3, fix=None):
    """fix = u: only points with c_u = (1,..,1) on its support (legitimate when supp c_u is everything: the torus
    b -> T b, c -> T^-1 c of diagonal matrices acts on the solution set; the count is then per orbit of T)"""
    H, q, circ, pat, sdr, r, others = load(name)
    nz = list(range(1, p)); vals = sorted(set(x[1] for x in H)); cvals = sorted(set(x[2] for x in H))
    bvar = [(v, i) for v in range(4) for i in range(r) if pat.get(('b', v, i), 0)]; bidx = {k: n for n, k in enumerate(bvar)}
    csup = {u: [i for i in range(r) if pat.get(('c', u, i), 0)] for u in range(4)}
    qc = [x for x in H if x[0] == q]
    lists = [(pp, [(x, None) for x in H if x[0] == pp] + [(x, pp) for x in qc], sdr[pp]) for pp in circ] + \
            [(g, [(x, None) for x in H if x[0] == g], k) for g, k in others.items()]
    tot = ind = 0; maxdim = 0
    for cs in itertools.product(*[itertools.product(nz if u != fix else [1], repeat=len(csup[u])) for u in range(4)]):
        C = {}
        for u in range(4):
            x = [0] * r
            for i, a in zip(csup[u], cs[u]): x[i] = a
            C[u] = x
        for Ns in itertools.product(nz, repeat=len(circ)):
            N = dict(zip(circ, Ns)); rows = []
            for _, cells, _k in lists:
                for i in range(r):
                    for j in range(r):
                        if i == j: continue
                        row = [0] * len(bvar)
                        for x, w in cells:
                            if (x[1], i) in bidx:
                                row[bidx[(x[1], i)]] = (row[bidx[(x[1], i)]] + (N[w] if w else 1) * C[x[2]][j]) % p
                        if any(row): rows.append(row)
            ns = nullspace(rows, len(bvar), p); maxdim = max(maxdim, len(ns))
            for co in itertools.product(range(p), repeat=len(ns)):
                b = [sum(a * v[t] for a, v in zip(co, ns)) % p for t in range(len(bvar))]
                if not all(b): continue
                B = {v: [0] * r for v in range(4)}
                for (v, i), a in zip(bvar, b): B[v][i] = a
                D = []; ok = True
                for _, cells, k in lists:
                    d = [sum((N[w] if w else 1) * B[x[1]][i] * C[x[2]][i] for x, w in cells) % p for i in range(r)]
                    if d[k] == 0: ok = False; break
                    D.append(d)
                if not ok: continue
                tot += 1
                # rank of the diagonals over F_p
                if len(nullspace([list(col) for col in zip(*D)], len(D), p)) == 0: ind += 1
    return tot, ind, maxdim

# ------------------------------------------------------------------ Part B
def padd(P, Q, s=1, mod=0):
    R = dict(P)
    for m, c in Q.items():
        c = R.get(m, 0) + s * c
        if mod: c %= mod
        if c: R[m] = c
        else: R.pop(m, None)
    return R
def pmul(P, Q, mod=0):
    R = {}
    for m1, c1 in P.items():
        for m2, c2 in Q.items():
            m = tuple(a + b for a, b in zip(m1, m2)); c = R.get(m, 0) + c1 * c2
            if mod: c %= mod
            if c: R[m] = c
            else: R.pop(m, None)
    return R
def strip(P):
    """divide by the monomial gcd (exact on the torus)"""
    if not P: return P
    g = [min(m[i] for m in P) for i in range(len(next(iter(P))))]
    if not any(g): return P
    return {tuple(a - b for a, b in zip(m, g)): c for m, c in P.items()}
def subst(P, vi, co, mrest, mod=0, cap=20000):
    """numerator of P with x_vi := mrest/co, co a one-term polynomial: sum_k P_k mrest^k co^(D-k)"""
    parts = {}
    for m, c in P.items():
        k = m[vi]; mm = m[:vi] + (0,) + m[vi + 1:]; parts.setdefault(k, {})[mm] = c
    if list(parts) == [0]: return P
    D = max(parts); R = {}; pw = {0: {tuple([0] * len(co_m(co))): 1}}
    for k in range(1, D + 1): pw[k] = pmul(pw[k - 1], mrest, mod)
    cw = {0: {tuple([0] * len(co_m(co))): 1}}
    for k in range(1, D + 1): cw[k] = pmul(cw[k - 1], co, mod)
    for k, Pk in parts.items():
        R = padd(R, pmul(pmul(Pk, pw[k], mod), cw[D - k], mod), 1, mod)
        if len(R) > cap: raise OverflowError
    return strip(R)
def co_m(co): return next(iter(co))
def propagate(name, mod=0, maxsteps=80):
    H, q, circ, pat, sdr, r, others = load(name)
    V = [('b', v, i) for v in range(4) for i in range(r) if pat.get(('b', v, i), 0)] + \
        [('c', v, i) for v in range(4) for i in range(r) if pat.get(('c', v, i), 0)] + [('N', p) for p in circ]
    idx = {k: n for n, k in enumerate(V)}; n = len(V)
    def mono(*ks):
        m = [0] * n
        for k in ks: m[idx[k]] += 1
        return tuple(m)
    qc = [x for x in H if x[0] == q]
    lists = [([(x, None) for x in H if x[0] == p] + [(x, p) for x in qc], sdr[p]) for p in circ] + \
            [([(x, None) for x in H if x[0] == g], k) for g, k in others.items()]
    eqs = []; need = []
    for cells, k in lists:
        for i in range(r):
            for j in range(r):
                e = {}
                for x, w in cells:
                    if ('b', x[1], i) in idx and ('c', x[2], j) in idx:
                        ks = [('b', x[1], i), ('c', x[2], j)] + ([('N', w)] if w else [])
                        e = padd(e, {mono(*ks): 1}, 1, mod)
                if i != j and e: eqs.append(e)
                elif i == k and i == j: need.append(e)
    solved = {}   # var index -> numerator of -rest (must stay nonzero)
    pivs = set()
    for step in range(maxsteps):
        eqs = [e for e in eqs if e]
        for e in eqs:
            if len(e) == 1: return ('monomial', next(iter(e.values())), sorted(pivs), step)
        if any(not e for e in need): return ('zero entry', None, sorted(pivs), step)
        if any(not e for e in solved.values()): return ('zero variable', None, sorted(pivs), step)
        best = None
        for e in sorted(eqs, key=len):
            for vi in range(n):
                if vi in solved: continue
                ds = set(m[vi] for m in e)
                if ds - {0, 1} or 1 not in ds: continue
                cof = {m[:vi] + (0,) + m[vi + 1:]: c for m, c in e.items() if m[vi] == 1}
                if len(cof) != 1: continue
                rest = {m: c for m, c in e.items() if m[vi] == 0}
                best = (vi, cof, rest); break
            if best: break
        if not best: return ('stuck', None, sorted(pivs), step)
        vi, cof, rest = best; pivs.add(next(iter(cof.values())))
        mrest = {m: (-c) % mod if mod else -c for m, c in rest.items()}
        try:
            eqs = [subst(e, vi, cof, mrest, mod) for e in eqs]
            need = [subst(e, vi, cof, mrest, mod) for e in need]
            solved = {k: subst(e, vi, cof, mrest, mod) for k, e in solved.items()}
        except OverflowError:
            return ('swell', None, sorted(pivs), step)
        solved[vi] = strip(mrest)
    return ('maxsteps', None, sorted(pivs), maxsteps)

# ------------------------------------------------------------------ Part C
def partC():
    rnd = random.Random(186); rr = lambda: Fr(rnd.choice([-5, -4, -3, -2, 2, 3, 4, 5, 7]), rnd.choice([1, 2, 3]))
    # R179 hand derivation, pattern r778_dump_4_181_1. Unknowns (pattern coordinates):
    # b0 = (b00, 0, b02), b1 = (b10, 0, b12), b2 = (b20, b21, 0), b3 = (0, b31, b32)
    # c0 = (c00, 0, c02), c1 = (c10, c11, 0), c2 = (c20, 0, c22), c3 = (0, c31, c32)
    # The text: all off-diagonal equations of D1, D2, M3 force D1[2,2] = 0. Check: the off-diagonal entries used are
    # D1(0,*), D1(*,0), D1(2,1), D2(2,*), D2(*,2), D2(0,1), M3(0,2). Solve them in closed form and evaluate.
    okc = True
    for _ in range(200):
        N1, N2, b20, b21, b31, b32, c10, c11, c31, c32 = [rr() for _ in range(10)]
        b10 = -N1 * b20                      # D1 row 0
        c00 = -N1 * c10                      # D1 column 0
        b02 = -N2 * b32                      # D2 row 2
        c22 = -N2 * c32                      # D2 column 2
        b12 = -N1 * b32 * c11 / c31          # D1 (2,1)
        b00 = -N2 * b20 * c31 / c11          # D2 (0,1)
        c02 = -b10 * c22 / b00               # M3 (0,2)
        c20 = rr()
        b0 = [b00, 0, b02]; b1 = [b10, 0, b12]; b2 = [b20, b21, 0]; b3 = [0, b31, b32]
        c0 = [c00, 0, c02]; c1 = [c10, c11, 0]; c2 = [c20, 0, c22]; c3 = [0, c31, c32]
        o = lambda b, c: [[b[i] * c[j] for j in range(3)] for i in range(3)]
        ad = lambda *Ms: [[sum(M[i][j] for M in Ms) for j in range(3)] for i in range(3)]
        sc = lambda s, M: [[s * x for x in row] for row in M]
        M0 = ad(o(b2, c3), o(b3, c1)); M1 = ad(o(b3, c0), o(b1, c3)); M2 = ad(o(b2, c2), o(b0, c1)); M3 = ad(o(b1, c2), o(b0, c0))
        D1 = ad(M1, sc(N1, M0)); D2 = ad(M2, sc(N2, M0))
        used_zero = all(D1[0][j] == 0 for j in (1, 2)) and all(D1[i][0] == 0 for i in (1, 2)) and D1[2][1] == 0 and \
                    all(D2[2][j] == 0 for j in (0, 1)) and all(D2[i][2] == 0 for i in (0, 1)) and D2[0][1] == 0 and M3[0][2] == 0
        rel1 = N1 * c32 * c11 == c31 * c02; rel2 = b12 * c31 == -N1 * b32 * c11
        okc = okc and used_zero and rel1 and rel2 and D1[2][2] == 0
    print("C1 R179 hand derivation (r778_dump_4_181_1): on 200 random rational points of the family cut out by the"
          " binomial entries used, the two relations hold and D1[2,2] = 0:", okc)
    assert okc
    # R180, step 3 identity: D1 = lam u c0^T + tau b1 e0^T + N1 (b1 - lam b3) c2^T + N1 mu b3 e1^T
    ok = True
    for _ in range(200):
        N1, N2, lam, mu, tau = [rr() for _ in range(5)]
        u = [rr(), rr(), 0]; b1 = [rr(), rr(), rr()]; b3 = [rr(), rr(), 0]; c0 = [rr(), rr(), 0]; c2 = [rr(), rr(), rr()]
        b2 = [lam * u[i] - N2 * b1[i] for i in range(3)]; b0 = [u[i] - N2 * b3[i] for i in range(3)]
        c3 = [N2 * c0[i] + (tau if i == 0 else 0) for i in range(3)]
        c1 = [(mu if i == 1 else 0) - lam * c2[i] for i in range(3)]
        o = lambda b, c: [[b[i] * c[j] for j in range(3)] for i in range(3)]
        e0 = [1, 0, 0]; e1 = [0, 1, 0]
        D1 = [[(o(b2, c0)[i][j] + o(b1, c3)[i][j] + N1 * (o(b1, c2)[i][j] + o(b3, c1)[i][j])) for j in range(3)] for i in range(3)]
        d = [b1[i] - lam * b3[i] for i in range(3)]
        F = [[lam * u[i] * c0[j] + tau * b1[i] * e0[j] + N1 * d[i] * c2[j] + N1 * mu * b3[i] * e1[j] for j in range(3)] for i in range(3)]
        D2 = [[(o(b0, c1)[i][j] + o(b2, c2)[i][j] + N2 * (o(b1, c2)[i][j] + o(b3, c1)[i][j])) for j in range(3)] for i in range(3)]
        G = [[u[i] * mu * e1[j] for j in range(3)] for i in range(3)]
        ok = ok and D1 == F and D2 == G
    print("C2 R180 step 3: D1 identity and D2 = mu u e1^T on 200 random rational parameter values:", ok)
    assert ok

if __name__ == '__main__':
    t0 = time.time()
    partC()
    dumps = ['r773_dump_0', 'r773_dump_1', 'r777_dump_4_171_1', 'r778_dump_4_171_1', 'r778_dump_4_181_1',
             'r783_dump_4_191_1', 'r785_dump_4_191_1', 'r785_dump_4_181_1', 'r789_dump_4_181_1', 'r789_dump_4_191_1']
    print("B. propagator (verdict, coefficient of the closing monomial, pivot coefficients, substitutions):")
    for d in dumps:
        if not os.path.exists(os.path.join(S22, d + '.pkl')): print('  ', d, 'missing'); continue
        print('  ', d, '| Z:', propagate(d, 0), '| mod 2:', propagate(d, 2)[:1] + propagate(d, 2)[3:], '| mod 3:', propagate(d, 3)[:1] + propagate(d, 3)[3:], flush=True)
    print("A. F_3 points (exact pattern, off-diagonal equations, SDR entries nonzero): (points, with independent diagonals, max nullity)")
    for d in dumps:
        if not os.path.exists(os.path.join(S22, d + '.pkl')): continue
        t1 = time.time(); print('  ', d, searchA(d), round(time.time() - t1, 1), 's', flush=True)
    if '--f5' in sys.argv:
        print("A'. F_5 points with c_0 = (1,1,1) (one per torus orbit): (points, with independent diagonals, max nullity)")
        for d in ['r785_dump_4_191_1']:
            t1 = time.time(); print('  ', d, searchA(d, 5, 0), round(time.time() - t1, 1), 's', flush=True)
    print('total', round(time.time() - t0, 1), 's')
