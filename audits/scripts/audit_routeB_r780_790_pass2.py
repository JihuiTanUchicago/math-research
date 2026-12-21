#!/usr/bin/env python3
"""Audit run 344 (pass 2 of row 26c-5s): proofs/STATUS_ROUTE_B_CLAUDE.md rounds 780 to 790, the item left open by
pass 1: the lattice code of R179 (experiments/s22/r780_binom.py) and the soundness generator of round 781.
Standard library only (the repository code needs sympy, which is not installed here).

PORT      a line-by-line port of rule() of r780_binom.py: same variable order (insertion order of the sympy symbols),
          same term order (lex, as sympy Poly.terms()), same insert() / reduce().
COMPLETE  my own decision of the statement of R179: all constants are -1 (every monomial has coefficient 1), so the
          implied relations are the Z-span L of the vectors (m1 - m2, 1) in Z^n + Z/2; a two-monomial SDR entry is
          forced to vanish over every field iff (m1 - m2, 1) is in L. Computed with a true Hermite normal form of the
          rows together with (0, 2).

T1  both rules on the recorded dumps, against the sentences of rounds 780 and 782.
T2  differential test on random patterns over the dump supports: PORT fires and COMPLETE does not (would be an
    unsound firing of the repository code) / COMPLETE fires and PORT does not (a missed firing).
T3  semantics of a firing: no torus point over F_2 (all coordinates 1) for every fired pattern of T2, and no point over
    F_3 (exhaustive) for a sample of them.
T4  the round 781 soundness test rebuilt with exact rational arithmetic: random genuinely feasible instances; neither
    rule may fire.
T5  R180 (r783_dump_4_191_1) over F_5: exhaustive count of points with c_2 = (1,1,1) (one per torus orbit), using
    searchA of the pass 1 script.
Usage: python3 audits/scripts/audit_routeB_r780_790_pass2.py [nT2] [nT4]      (defaults 20000, 3000)
"""
import pickle, os, sys, random, itertools, time
from fractions import Fraction as Fr
HERE = os.path.dirname(os.path.abspath(__file__)); S22 = os.path.join(HERE, '..', '..', 'experiments', 's22')
sys.path.insert(0, HERE)

def load(name):
    t = pickle.load(open(os.path.join(S22, name + '.pkl'), 'rb')); H, q, circ, pat, sdr, r = t[:6]
    others = dict(t[6]) if len(t) > 6 else {g: [i for i in range(r) if i not in set(sdr.values())][0]
                                            for g in set(x[0] for x in H) if g != q and g not in circ}
    return list(H), q, list(circ), dict(pat), dict(sdr), others, r

def entries(H, q, circ, pat, sdr, others, r):
    """entries as lists of monomials (tuples of variable indices); variable order as in r780_binom.entries"""
    idx = {}
    def var(k): return idx.setdefault(k, len(idx))
    qc = [x for x in H if x[0] == q]; lists = []
    for p in circ:
        var(('N', p)); lists.append(([(x, None) for x in H if x[0] == p] + [(x, p) for x in qc], sdr[p]))
    for g, k in others.items(): lists.append(([(x, None) for x in H if x[0] == g], k))
    offd, need = [], []
    for cells, k in lists:
        for i in range(r):
            for j in range(r):
                e = []
                for x, w in cells:
                    hb = pat.get(('b', x[1], i), 0); hc = pat.get(('c', x[2], j), 0)
                    vb = var(('b', x[1], i)) if hb else None; vc = var(('c', x[2], j)) if hc else None
                    if hb and hc: e.append(tuple(sorted([vb, vc] + ([idx[('N', w)]] if w is not None else []))))
                assert len(set(e)) == len(e)        # every monomial has coefficient 1
                if i != j: offd.append(e)
                elif i == k: need.append(e)
    return idx, offd, need
def expo(m, n):
    v = [0] * n
    for a in m: v[a] = 1
    return v
def diffs(e, n):
    """sympy Poly.terms() order: lex descending on exponent vectors"""
    a, b = sorted((expo(m, n) for m in e), reverse=True)
    return [x - y for x, y in zip(a, b)]

def port(H, q, circ, pat, sdr, others, r):
    idx, offd, need = entries(H, q, circ, pat, sdr, others, r); n = len(idx)
    if any(len(e) == 1 for e in offd): return 'monomial'
    if any(len(e) == 0 for e in need): return 'zero SDR entry'
    rows = [(diffs(e, n), Fr(-1)) for e in offd if len(e) == 2]
    basis = []
    def reduce(v, c):
        v = list(v)
        for piv, bv, bc in basis:
            if v[piv] != 0:
                if v[piv] % bv[piv] != 0: return v, c, False
                t = v[piv] // bv[piv]
                v = [a - t * b for a, b in zip(v, bv)]; c = c / (bc ** t) if t >= 0 else c * (bc ** (-t))
        return v, c, True
    def insert(v, c):
        for k in range(len(basis)):
            piv, bv, bc = basis[k]
            if v[piv] == 0: continue
            a, b = bv[piv], v[piv]
            while b != 0:
                t = a // b
                bv, v = v, [x - t * y for x, y in zip(bv, v)]
                bc, c = c, (bc / (c ** t) if t >= 0 else bc * (c ** (-t)))
                a, b = b, a - t * b
            if bv[piv] < 0: bv = [-x for x in bv]; bc = 1 / bc
            basis[k] = (piv, bv, bc)
        if any(v):
            piv = next(i for i, x in enumerate(v) if x)
            if v[piv] < 0: v = [-x for x in v]; c = 1 / c
            basis.append((piv, v, c)); basis.sort(key=lambda z: z[0])
            return None
        return c
    for v, c in rows:
        res = insert(v, c)
        if res is not None and res != 1 and (res == 0 or res == 2 or res == Fr(1, 2)): return 'inconsistent'
    broken = any(any(bv[:piv]) for piv, bv, bc in basis) or len(set(p for p, _, _ in basis)) < len(basis)
    for e in need:
        if len(e) == 2:
            v, c, ok = reduce(diffs(e, n), Fr(1))
            if ok and not any(v) and Fr(1) / c == -1: return 'zero SDR entry (lattice)'
    return 'broken-echelon' if broken else None

def hnf(rows, n):
    """echelon basis of the Z-span of integer rows (true Hermite elimination column by column)"""
    rows = [r[:] for r in rows if any(r)]; out = []
    for col in range(n):
        act = [r for r in rows if r[col]]; rows = [r for r in rows if not r[col]]
        while len(act) > 1:
            act.sort(key=lambda r: abs(r[col])); p = act[0]; new = [p]
            for r in act[1:]:
                t = r[col] // p[col]; r = [a - t * b for a, b in zip(r, p)]
                (new if r[col] else rows).append(r)
            act = new
            rows = [r for r in rows if any(r)]
        if act: out.append((col, act[0]))
    return out
def member(basis, v):
    v = v[:]
    for col, p in basis:
        if v[col]:
            if v[col] % p[col]: return False
            t = v[col] // p[col]; v = [a - t * b for a, b in zip(v, p)]
    return not any(v)
def complete(H, q, circ, pat, sdr, others, r):
    idx, offd, need = entries(H, q, circ, pat, sdr, others, r); n = len(idx)
    if any(len(e) == 1 for e in offd): return 'monomial'
    if any(len(e) == 0 for e in need): return 'zero SDR entry'
    B = hnf([diffs(e, n) + [1] for e in offd if len(e) == 2] + [[0] * n + [2]], n + 1)
    for e in need:
        if len(e) == 2 and member(B, diffs(e, n) + [1]): return 'zero SDR entry (lattice)'
    return None

# ---------------------------------------------------------------- F_2, F_3 points of an explicit pattern
def f2_point(H, q, circ, pat, sdr, others, r):
    idx, offd, need = entries(H, q, circ, pat, sdr, others, r)
    return all(len(e) % 2 == 0 for e in offd) and all(len(e) % 2 == 1 for e in need)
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
    basis = []
    for f in [c for c in range(n) if c not in piv]:
        v = [0] * n; v[f] = 1
        for i, c in enumerate(piv): v[c] = (-rows[i][f]) % p
        basis.append(v)
    return basis
def f3_points(H, q, circ, pat, sdr, others, r, p=3, limit=10 ** 7):
    bvar = sorted(k[1:] for k, v in pat.items() if v and k[0] == 'b'); bidx = {k: n for n, k in enumerate(bvar)}
    cvar = sorted(k[1:] for k, v in pat.items() if v and k[0] == 'c')
    qc = [x for x in H if x[0] == q]
    lists = [([(x, None) for x in H if x[0] == pp] + [(x, pp) for x in qc], sdr[pp]) for pp in circ] + \
            [([(x, None) for x in H if x[0] == g], k) for g, k in others.items()]
    tot = 0; work = 0
    for cs in itertools.product(range(1, p), repeat=len(cvar)):
        C = dict(zip(cvar, cs))
        for Ns in itertools.product(range(1, p), repeat=len(circ)):
            N = dict(zip(circ, Ns)); rows = []
            for cells, _k in lists:
                for i in range(r):
                    for j in range(r):
                        if i == j: continue
                        row = [0] * len(bvar)
                        for x, w in cells:
                            if (x[1], i) in bidx and (x[2], j) in C:
                                row[bidx[(x[1], i)]] = (row[bidx[(x[1], i)]] + (N[w] if w is not None else 1) * C[(x[2], j)]) % p
                        if any(row): rows.append(row)
            ns = nullspace(rows, len(bvar), p); work += p ** len(ns)
            if work > limit: return None
            for co in itertools.product(range(p), repeat=len(ns)):
                b = [sum(a * v[t] for a, v in zip(co, ns)) % p for t in range(len(bvar))]
                if not all(b): continue
                Bv = dict(zip(bvar, b))
                if all(sum((N[w] if w is not None else 1) * Bv.get((x[1], k), 0) * C.get((x[2], k), 0) for x, w in cells) % p
                       for cells, k in lists): tot += 1
    return tot

# ---------------------------------------------------------------- rational nullspace (T4)
def qnull(rows, n):
    rows = [[Fr(x) for x in r] for r in rows]; piv = []; rk = 0
    for c in range(n):
        s = next((i for i in range(rk, len(rows)) if rows[i][c]), None)
        if s is None: continue
        rows[rk], rows[s] = rows[s], rows[rk]
        f = rows[rk][c]; rows[rk] = [x / f for x in rows[rk]]
        for i in range(len(rows)):
            if i != rk and rows[i][c]:
                f = rows[i][c]; rows[i] = [x - f * y for x, y in zip(rows[i], rows[rk])]
        piv.append(c); rk += 1
    basis = []
    for f in [c for c in range(n) if c not in piv]:
        v = [Fr(0)] * n; v[f] = Fr(1)
        for i, c in enumerate(piv): v[c] = -rows[i][f]
        basis.append(v)
    return basis

DUMPS = ['r773_dump_0', 'r773_dump_1', 'r777_dump_4_171_1', 'r778_dump_4_171_1', 'r778_dump_4_181_1', 'r783_dump_4_191_1',
         'r785_dump_4_191_1', 'r785_dump_4_181_1', 'r789_dump_4_181_1', 'r789_dump_4_191_1']
if __name__ == '__main__':
    nT2 = int(sys.argv[1]) if len(sys.argv) > 1 else 20000; nT4 = int(sys.argv[2]) if len(sys.argv) > 2 else 3000
    random.seed(344); t0 = time.time()
    print('T1 dumps: (PORT, COMPLETE)')
    for d in DUMPS:
        a = load(d); print('   %-20s %s | %s' % (d, port(*a), complete(*a)))
    H, q, circ, pat, sdr, others, r = load('r773_dump_0')
    Hc = [x for x in H if x[0] != 3]
    print('   r773_dump_0 circuit-only part: %s | %s' % (port(Hc, q, circ, pat, sdr, {}, r), complete(Hc, q, circ, pat, sdr, {}, r)))

    print('T2 random patterns on the dump supports (%d)' % nT2)
    st = {'port fires': 0, 'complete fires': 0, 'lattice firings (complete)': 0, 'PORT ONLY (unsound)': 0,
          'complete only (missed by port)': 0, 'echelon broken in port': 0}
    fired = []; missed = []
    for t in range(nT2):
        H, q, circ, pat0, sdr, others, r = load(random.choice(DUMPS)) if t % 500 == 0 else cur
        cur = (H, q, circ, pat0, sdr, others, r)
        dens = random.choice([0.5, 0.65, 0.8])
        while True:
            pat = {k: int(random.random() < dens) for k in pat0}
            if all(any(pat[(kind, v, i)] for i in range(r)) for kind in 'bc' for v in range(4) if (kind, v, 0) in pat): break
        a = (H, q, circ, pat, sdr, others, r)
        P = port(*a); C = complete(*a)
        if P == 'broken-echelon': st['echelon broken in port'] += 1; P = None
        st['port fires'] += P is not None; st['complete fires'] += C is not None
        if C and 'lattice' in C:
            st['lattice firings (complete)'] += 1; fired.append(a)
        if P and not C: st['PORT ONLY (unsound)'] += 1; print('   PORT ONLY', a)
        if C and not P: st['complete only (missed by port)'] += 1; missed.append(a)
    print('  ', st)
    if missed:
        H, q, circ, pat, sdr, others, r = missed[0]
        print('   first missed pattern: H', H, 'q', q, 'K', circ, 'sdr', sdr, 'others', others)
        print('     nonzero:', sorted(k for k, v in pat.items() if v))

    print('T3 semantics of the lattice firings of T2')
    bad2 = sum(f2_point(*a) for a in fired)
    print('   fired patterns with a torus point over F_2: %d of %d' % (bad2, len(fired)))
    fired.sort(key=lambda a: sum(a[3].values()))
    for label, pool, cap in (('missed by PORT', missed, 30), ('fired (fewest nonzero coordinates first)', fired, 80)):
        done = pts = 0; tt = time.time()
        for a in pool:
            if done >= cap or time.time() - tt > 120: break
            n3 = f3_points(*a, limit=2 * 10 ** 6)
            if n3 is None: continue
            done += 1; pts += n3
        print('   exhaustive F_3 search, %s: %d patterns, %d points in total' % (label, done, pts))
    ctrl = load('r777_dump_4_171_1'); print('   control (r777_dump_4_171_1, relaxed feasible, pass 1 count 512): %s' % f3_points(*ctrl))

    print('T4 feasible instances over Q (generator of r781_sound.py, exact rationals), %d tries' % nT4)
    sups = [load(f)[0] for f in ['r773_dump_0', 'r773_dump_1', 'r777_dump_4_171_1', 'r778_dump_4_181_1', 'r783_dump_4_191_1']]
    r = 3; st = {'tried': 0, 'feasible': 0, 'port fired': 0, 'complete fired': 0, 'two-monomial SDR entries seen': 0}
    for t in range(nT4):
        H = random.choice(sups); groups = sorted(set(x[0] for x in H)); q = random.choice(groups)
        rest = [g for g in groups if g != q]; circ = random.sample(rest, random.choice([1, 2]))
        oth = [g for g in rest if g not in circ and random.random() < 0.5]
        H = [x for x in H if x[0] in circ or x[0] in oth or x[0] == q]
        bv = sorted(set(x[1] for x in H)); cv = sorted(set(x[2] for x in H))
        C = {v: [0 if random.random() < 0.4 else random.choice([-3, -2, -1, 1, 2, 3]) for _ in range(r)] for v in cv}
        if any(not any(C[v]) for v in cv): continue
        N = {p: random.choice([-2, -1, 1, 2, 3]) for p in circ}; qc = [x for x in H if x[0] == q]
        lists = [[(x, 1) for x in H if x[0] == p] + [(x, N[p]) for x in qc] for p in circ] + [[(x, 1) for x in H if x[0] == g] for g in oth]
        bidx = {(v, i): k for k, (v, i) in enumerate((v, i) for v in bv for i in range(r))}
        rows = []
        for cells in lists:
            for i in range(r):
                for j in range(r):
                    if i == j: continue
                    row = [0] * len(bidx)
                    for x, w in cells: row[bidx[(x[1], i)]] += w * C[x[2]][j]
                    rows.append(row)
        ns = qnull(rows, len(bidx)); st['tried'] += 1
        if not ns: continue
        co = [random.choice([-2, -1, 1, 2, 3]) for _ in ns]
        vec = [sum(a * v[k] for a, v in zip(co, ns)) for k in range(len(bidx))]
        B = {v: [vec[bidx[(v, i)]] for i in range(r)] for v in bv}
        if any(not any(B[v]) for v in bv): continue
        assert all(sum(w * B[x[1]][i] * C[x[2]][j] for x, w in cells) == 0 for cells in lists for i in range(r) for j in range(r) if i != j)
        D = [[sum(w * B[x[1]][i] * C[x[2]][i] for x, w in cells) for i in range(r)] for cells in lists]
        sd = [p for p in itertools.product(range(r), repeat=len(lists)) if all(D[k][p[k]] != 0 for k in range(len(lists)))]
        if not sd: continue
        s_ = random.choice(sd); st['feasible'] += 1
        pat = {}
        for v in bv:
            for i in range(r): pat[('b', v, i)] = int(B[v][i] != 0)
        for v in cv:
            for i in range(r): pat[('c', v, i)] = int(C[v][i] != 0)
        sdr = {p: s_[k] for k, p in enumerate(circ)}; others = {g: s_[len(circ) + k] for k, g in enumerate(oth)}
        a = (H, q, circ, pat, sdr, others, r)
        st['two-monomial SDR entries seen'] += sum(len(e) == 2 for e in entries(*a)[2])
        P = port(*a); Cc = complete(*a)
        if P and P != 'broken-echelon': st['port fired'] += 1; print('   PORT FIRED ON FEASIBLE', a)
        if Cc: st['complete fired'] += 1; print('   COMPLETE FIRED ON FEASIBLE', a)
    print('  ', st)

    print('T5 R180 over F_5 (r783_dump_4_191_1, c_2 = (1,1,1)): (points, with independent diagonals, max nullity)')
    import audit_routeB_r780_790 as p1
    print('  ', p1.searchA('r783_dump_4_191_1', p=5, fix=2))
    print('time %.0f s' % (time.time() - t0))
