#!/usr/bin/env python3
"""Audit run 328: pass 2 of rounds 686 to 690 (row 26c-21x) and 691 to 696 (row 26c-21y) of
proofs/SLICE_STRENGTH_FQ_CLAUDE.md.  Standard library only.
Needs the exhaustive F_2 enumerator of run 327:
    gcc -O2 -o /tmp/full_f2 audits/scripts/audit_r674_r684_full_pass2.c
Usage: python3 audit_r686_r696_pass2.py [tests] [seed]     tests: subset of 1234567, default all
 T1  R148 (clean => PIM) on ALL full restrictions over F_2 of random tight supports: every sigma in
     supp(D), every choice of covers gives a perfect induced matching (PIM).
 T2  R149: the statement S(Z, X) itself, for every full restriction, every nonempty set X of
     singleton cells, both readings of 'proportional'; the induction step universally (every I''),
     with the claims of step 2 asserted; full => PIM.
 T3  cancellation deletion lemma of round 695 on every genuine cancellation group.
 T4  the 6-cell example of the note to round 687 (c) over GF(4): original recipe fails, repaired works.
 T5  census of round 694: all-pairs supports with three a-values and no PIM, tight / not tight.
 T6  tight linear supports with two a-values and no PIM (round 687 (c), round 694).
 T7  round 696: the example (PIMs of the remainder and of the rest).
 T8  R148 with the repair of run 173 on PLANTED clean full restrictions over F_3, F_5, F_7 whose index
     multigraph has double edges with pendant edges (and longer cycles): every sigma, every choice of
     covers without a shared value inside a double edge must be a PIM; counts the unrestricted
     selections that are not."""
import sys, random, subprocess, itertools, time
from fractions import Fraction
T0 = time.time()
tests = sys.argv[1] if len(sys.argv) > 1 else '12345678'
rng = random.Random(int(sys.argv[2]) if len(sys.argv) > 2 else 328)
def stamp(s): print('  [%.0fs] %s' % (time.time() - T0, s)); sys.stdout.flush()

# ---------- supports ----------
def compress(cells):
    out = []
    maps = [{}, {}, {}]
    for x in sorted(cells):
        out.append(tuple(maps[f].setdefault(x[f], len(maps[f])) for f in range(3)))
    return out
def is_tight(cells):
    """injective labellings with constant sum 0 exist  <=>  no difference of two labels of the same
    factor lies in the row space of the system (then a generic rational solution is injective)."""
    cells = compress(cells)
    n = [1 + max(x[f] for x in cells) for f in range(3)]
    off = [0, n[0], n[0] + n[1]]; N = sum(n)
    rows = []
    for x in cells:
        r = [Fraction(0)] * N
        for f in range(3): r[off[f] + x[f]] = Fraction(1)
        rows.append(r)
    # echelon form
    piv = []; ech = []
    for r in rows:
        r = r[:]
        for p, e in zip(piv, ech):
            if r[p]: 
                k = r[p]; r = [a - k * b for a, b in zip(r, e)]
        p = next((j for j in range(N) if r[j]), None)
        if p is None: continue
        k = r[p]; r = [a / k for a in r]
        ech.append(r); piv.append(p)
    def inspan(v):
        v = v[:]
        for p, e in zip(piv, ech):
            if v[p]:
                k = v[p]; v = [a - k * b for a, b in zip(v, e)]
        return not any(v)
    for f in range(3):
        for u in range(n[f]):
            for w in range(u + 1, n[f]):
                v = [Fraction(0)] * N; v[off[f] + u] = Fraction(1); v[off[f] + w] = Fraction(-1)
                if inspan(v): return False
    return True
def random_tight(d, nb, nc, R=4):
    while True:
        al = rng.sample(range(-R, R + 1), d); be = rng.sample(range(-R, R + 1), nb); ga = rng.sample(range(-2 * R, 2 * R + 1), nc)
        full = [(a, b, c) for a in range(d) for b in range(nb) for c in range(nc) if al[a] + be[b] + ga[c] == 0]
        rng.shuffle(full)
        cnt = [{}, {}, {}]; cells = []
        for x in full:
            if all(cnt[f].get(x[f], 0) < 2 for f in range(3)) and rng.random() < 0.85:
                cells.append(x)
                for f in range(3): cnt[f][x[f]] = cnt[f].get(x[f], 0) + 1
        if len(set(x[0] for x in cells)) == d:
            return compress(cells)
def groups(cells):
    g = {}
    for x in cells: g.setdefault(x[0], []).append(x)
    return g
def is_pim(cells, I):
    I = set(I)
    if set(x[0] for x in I) != set(x[0] for x in cells) or len(set(x[0] for x in I)) != len(I): return False
    bs = [x[1] for x in I]; cs = [x[2] for x in I]
    if len(set(bs)) != len(I) or len(set(cs)) != len(I): return False
    bs, cs = set(bs), set(cs)
    return not any(y not in I and y[1] in bs and y[2] in cs for y in cells)
def pims(cells):
    g = groups(cells)
    return [I for I in itertools.product(*[g[a] for a in sorted(g)]) if is_pim(cells, I)]

# ---------- full restrictions over F_2 (vectors = bit masks over the output indices) ----------
def restrictions(cells, d):
    nb = 1 + max(x[1] for x in cells); nc = 1 + max(x[2] for x in cells)
    inp = '1 %d %d %d %d %s\n' % (d, nb, nc, len(cells), ' '.join('%d %d %d' % x for x in cells))
    out = subprocess.run(['/tmp/full_f2'], input=inp, capture_output=True, text=True).stdout.split('\n')
    res = []
    for line in out:
        if line.startswith('R'):
            l, r = line[1:].split('|')
            bv = [int(t) for t in l.split()]; rows = [int(t) for t in r.split()]
            cv = [sum(((rows[l2] >> c) & 1) << l2 for l2 in range(d)) for c in range(nc)]
            res.append((bv, cv))
    return res
def Mmat(G, bv, cv, live):
    """entries (r, s) of sum_x b_x c_x^T restricted to live, as a dict of parities"""
    m = {}
    for x in G:
        b = bv[x[1]] & live; c = cv[x[2]] & live
        r = 0
        while b >> r:
            if b >> r & 1:
                s = 0
                while c >> s:
                    if c >> s & 1: m[(r, s)] = m.get((r, s), 0) ^ 1
                    s += 1
            r += 1
    return {k for k, v in m.items() if v}
def rank2(rows):
    bas = {}
    for x in rows:
        while x:
            h = x.bit_length() - 1
            if h in bas: x ^= bas[h]
            else: bas[h] = x; break
    return len(bas)
def Dmat(cells, bv, cv, live):
    """returns dict a-value -> diagonal mask, or None if some M_p is not diagonal"""
    D = {}
    for a, G in groups(cells).items():
        m = Mmat(G, bv, cv, live)
        if any(r != s for r, s in m): return None
        D[a] = sum(1 << r for r, s in m)
    return D
def is_full(cells, bv, cv, live):
    D = Dmat(cells, bv, cv, live)
    k = bin(live).count('1')
    return D is not None and len(D) == k and rank2(list(D.values())) == k
def pure(v): return v != 0 and v & (v - 1) == 0

def avoid_ok(I, X, bv, cv, live, strict):
    idx = [bv[x[1]] & live for x in X]
    for z in I:
        if z in X: continue
        for v in (bv[z[1]] & live, cv[z[2]] & live):
            for e in idx:
                if v == e or (not strict and v == 0): return False
    return True
def S_solutions(cells, X, bv, cv, live, strict):
    return [I for I in pims(cells) if set(X) <= set(I) and avoid_ok(I, X, bv, cv, live, strict)]

def t12():
    st = dict(supports=0, full_supports=0, restr=0, clean=0, clean_sel=0, rank2pairs=0, S_inst=0, steps=0, stepI=0,
              case_i=0, case_ii=0, canc=0, canc_b=0, canc_c=0, vanish=0, d3=0, d4=0)
    plan = [(3, 4, 4, 300), (3, 5, 5, 300), (3, 6, 6, 200), (4, 4, 5, 250), (4, 5, 5, 250), (4, 5, 6, 120), (4, 5, 7, 60)]
    for d, nb, nc, N in plan:
        done = 0
        while done < N:
            cells = random_tight(d, nb, nc)
            if 1 + max(x[1] for x in cells) < d or 1 + max(x[2] for x in cells) < d: continue
            assert is_tight(cells)
            st['supports'] += 1; done += 1
            RR = restrictions(cells, d)
            if not RR: continue
            st['full_supports'] += 1; st['d%d' % d] += 1
            live = (1 << d) - 1
            P = pims(cells)
            assert P, ('full support without PIM', cells)
            g = groups(cells)
            if len(RR) > 4000: RR = rng.sample(RR, 4000)
            for bv, cv in RR:
                st['restr'] += 1
                assert is_full(cells, bv, cv, live)          # independent check of the C program
                D = Dmat(cells, bv, cv, live)
                vanishing = [x for x in cells if bv[x[1]] == 0 or cv[x[2]] == 0]
                st['vanish'] += bool(vanishing)
                grank = {a: bin(D[a]).count('1') for a in g}
                canc = [a for a in g if len(g[a]) == 2 and grank[a] == 1 and not any(x in vanishing for x in g[a])]
                if '1' in tests and not canc:
                    st['clean'] += 1
                    # no rank-2 double edge over F_2
                    r2 = [D[a] for a in g if grank[a] == 2]
                    assert len(set(r2)) == len(r2)
                    aa = sorted(g)
                    for sig in itertools.permutations(range(d)):
                        if not all(D[a] >> sig[k] & 1 for k, a in enumerate(aa)): continue
                        cov = [[x for x in g[a] if bv[x[1]] >> sig[k] & 1 and cv[x[2]] >> sig[k] & 1] for k, a in enumerate(aa)]
                        assert all(cov)
                        for S in itertools.product(*cov):
                            st['clean_sel'] += 1
                            assert is_pim(cells, S), ('R148 fails', cells, bv, cv, S)
                if '3' in tests:
                    for a in canc:
                        st['canc'] += 1
                        x, x2 = g[a]
                        i = D[a]; assert pure(i)
                        cpar = cv[x[2]] == i and cv[x2[2]] == i
                        bpar = bv[x[1]] == i and bv[x2[1]] == i
                        assert cpar or bpar, ('cancellation group not pure-parallel', cells, bv, cv, a)
                        st['canc_c'] += cpar; st['canc_b'] += bpar
                        rest = [z for z in cells if (bv[z[1]] & ~i) and (cv[z[2]] & ~i)]
                        assert x not in rest and x2 not in rest
                        assert set(z[0] for z in rest) == set(g) - {a}
                        assert is_full(rest, bv, cv, live & ~i)
                if '2' in tests:
                    sing = [g[a][0] for a in g if len(g[a]) == 1]
                    for x in sing:
                        assert pure(bv[x[1]]) and bv[x[1]] == cv[x[2]] == D[x[0]]
                    for k in range(1, len(sing) + 1):
                        for X in itertools.combinations(sing, k):
                            for strict in (True, False):
                                st['S_inst'] += 1
                                assert S_solutions(cells, X, bv, cv, live, strict), ('S(Z, X) fails', cells, bv, cv, X, strict)
                            for x in X:
                                step(cells, X, x, bv, cv, live, st)
    return st
def step(cells, X, x, bv, cv, live, st):
    i = bv[x[1]] & live
    Z2 = [z for z in cells if (bv[z[1]] & live & ~i) and (cv[z[2]] & live & ~i)]
    live2 = live & ~i
    assert x not in Z2 and is_full(Z2, bv, cv, live2)
    assert set(z[0] for z in Z2) == set(z[0] for z in cells) - {x[0]}
    X2 = [z for z in X if z != x]
    assert all(z in Z2 for z in X2)
    g = groups(cells); g2 = groups(Z2)
    for f in (1, 2):                          # f = 1: b-partner y ; f = 2: c-partner w
        ys = [z for z in cells if z != x and z[f] == x[f]]
        if not ys: continue
        y = ys[0]
        assert len(g[y[0]]) == 2
        y2 = [z for z in g[y[0]] if z != y][0]
        assert y2 in Z2 and y not in Z2
        vb, vc = (bv[y2[1]] & live, cv[y2[2]] & live) if f == 1 else (cv[y2[2]] & live, bv[y2[1]] & live)
        # f = 1: c_{y2} ~ e_j, b_{y2} in span(e_i, e_j); f = 2: roles of b and c exchanged
        assert pure(vc) and vc != i and (vb & ~(i | vc)) == 0 and (vb & vc)
        if vb & i:
            st['case_ii'] += 1
            assert len(g2[y2[0]]) == 1
            X2.append(y2)
            other = [z for z in cells if z != y and z[3 - f] == y[3 - f]]
            if other:
                tv = (cv[other[0][2]] if f == 1 else bv[other[0][1]]) & live2
                assert tv == vc
        else:
            st['case_i'] += 1
            other = [z for z in cells if z != y and z[3 - f] == y[3 - f]]
            assert not other or other[0] not in Z2
    assert len(set(X2)) == len(X2)
    for strict in (True, False):
        st['steps'] += 1
        for I2 in S_solutions(Z2, X2, bv, cv, live2, strict):
            st['stepI'] += 1
            I = list(I2) + [x]
            assert is_pim(cells, I) and avoid_ok(I, X, bv, cv, live, strict), ('induction step fails', cells, bv, cv, X, x, I2)

# ---------- T4: GF(4) ----------
def t4():
    mul = [[0, 0, 0, 0], [0, 1, 2, 3], [0, 2, 3, 1], [0, 3, 1, 2]]      # 2 = w, 3 = w + 1
    def det3(m):
        s = 0
        for p in itertools.permutations(range(3)):
            s ^= mul[mul[m[0][p[0]]][m[1][p[1]]]][m[2][p[2]]]
        return s
    w = 2
    Z = {'P1': (0, 0, 0), 'P2': (0, 1, 1), 'Q1': (1, 2, 2), 'Q2': (1, 3, 3), 'W': (2, 0, 2), "W'": (2, 4, 4)}
    bvec = {0: (1, 0, 0), 1: (1, 1, 0), 2: (1, w, 0), 3: (0, w, 0), 4: (0, 0, 1)}
    cvec = {0: (1, 1, 0), 1: (0, 1, 0), 2: (1, 0, 0), 3: (1, 1, 0), 4: (0, 0, 1)}
    cells = list(Z.values())
    assert is_tight(cells)
    D = []
    for a in range(3):
        M = [[0] * 3 for _ in range(3)]
        for x in cells:
            if x[0] == a:
                for r in range(3):
                    for s in range(3): M[r][s] ^= mul[bvec[x[1]][r]][cvec[x[2]][s]]
        assert all(M[r][s] == 0 for r in range(3) for s in range(3) if r != s)
        D.append([M[r][r] for r in range(3)])
    assert D == [[1, 1, 0], [1, w, 0], [1, 0, 1]] and det3(D) != 0
    # all groups have rank 2 (two nonzero diagonal entries): the restriction is full and clean, J_0 = J_1 = {0,1}
    sub = [x for x in cells if x[0] < 2]
    bad = [I for I in pims(sub) if not is_pim(cells, list(I) + [Z["W'"]])]
    assert (Z['P1'], Z['Q1']) in bad
    good = 0; tot = 0
    for sig in itertools.permutations(range(3)):
        if not all(D[a][sig[a]] for a in range(3)): continue
        cov = [[x for x in cells if x[0] == a and mul[bvec[x[1]][sig[a]]][cvec[x[2]][sig[a]]]] for a in range(3)]
        for S in itertools.product(*cov):
            tot += 1
            shares = any(S[u][f] == S[v][f] for u in range(3) for v in range(u) for f in (1, 2))
            if not shares:
                assert is_pim(cells, S); good += 1
    print('T4  GF(4): 6-cell example is a clean full restriction with the double edge J_0 = J_1 = {0,1} and the pendant edge'
          ' J_2 = {0,2}; %d of %d PIMs of Z[{0,1}] are surrounded after adding W\' (original recipe of 687 (c) fails in'
          ' characteristic 2 over GF(4)); cover selections: %d, without a shared value: %d, all of these are PIMs' % (len(bad), len(pims(sub)), tot, good))

# ---------- T5, T6: censuses ----------
def census(sizes):
    """supports with a-groups of the given sizes, value degree <= 2, linear; b- and c-structure = matchings
    on the cells (edge = shared value) with no edge inside a group, edge-disjoint.  Returns classes of
    supports WITHOUT PIM up to permutations of equal-size groups, of cells inside a group, of values."""
    cellsid = []; grp = []
    for a, s in enumerate(sizes):
        for k in range(s): cellsid.append((a, k)); grp.append(a)
    n = len(cellsid)
    edges = [(u, v) for u in range(n) for v in range(u + 1, n) if grp[u] != grp[v]]
    def matchings(k=0, used=0):
        if k == len(edges): yield (); return
        yield from matchings(k + 1, used)
        u, v = edges[k]
        if not (used >> u & 1 or used >> v & 1):
            for m in matchings(k + 1, used | 1 << u | 1 << v): yield (edges[k],) + m
    ms = list(matchings())
    def build(mb, mc):
        lab = []
        for m in (mb, mc):
            l = [None] * n; t = 0
            for u, v in m: l[u] = l[v] = t; t += 1
            for u in range(n):
                if l[u] is None: l[u] = t; t += 1
            lab.append(l)
        return [(grp[u], lab[0][u], lab[1][u]) for u in range(n)]
    # symmetries: permutations of the cells preserving the group partition (group sizes respected)
    syms = []
    for gp in itertools.permutations(range(len(sizes))):
        if any(sizes[gp[a]] != sizes[a] for a in range(len(sizes))): continue
        for sw in itertools.product(*[itertools.permutations(range(s)) for s in sizes]):
            syms.append([cellsid.index((gp[a], sw[a][k])) for a, k in cellsid])
    def canon(mb, mc, swap):
        best = None
        for pair in ((mb, mc), (mc, mb)) if swap else ((mb, mc),):
            for s in syms:
                key = tuple(tuple(sorted(tuple(sorted((s[u], s[v]))) for u, v in m)) for m in pair)
                if best is None or key < best: best = key
        return best
    classes = {False: {}, True: {}}; raw = 0
    for mb in ms:
        sb = set(mb)
        for mc in ms:
            if sb & set(mc): continue
            cells = build(mb, mc)
            if pims(cells): continue
            raw += 1
            for swap in (False, True):
                classes[swap].setdefault(canon(mb, mc, swap), cells)
    return raw, classes
def connected(cells):
    comp = {x: x for x in cells}
    def find(x):
        while comp[x] != x: x = comp[x]
        return x
    for x in cells:
        for y in cells:
            if x != y and any(x[f] == y[f] for f in range(3)): comp[find(x)] = find(y)
    return len(set(find(x) for x in cells)) == 1
def t5():
    raw, cl = census([2, 2, 2])
    for swap in (False, True):
        reps = list(cl[swap].values())
        ti = [is_tight(c) for c in reps]
        co = [connected(c) for c in reps]
        print('T5  d = 3 all-pairs, no PIM, classes %s the exchange of b and c: %d (raw %d); tight %d, not tight %d;'
              ' connected: tight %d, not tight %d' % ('WITH' if swap else 'without', len(reps), raw, sum(ti), len(ti) - sum(ti),
              sum(1 for t, c in zip(ti, co) if t and c), sum(1 for t, c in zip(ti, co) if not t and c)))
    # which of the tight classes are full over F_2 (Lemma F says none)
    reps = [c for c in cl[True].values() if is_tight(c)]
    nfull = sum(1 for c in reps if restrictions(c, 3))
    print('T5  tight classes (with b/c exchange) that are full over F_2 by exhaustion: %d of %d' % (nfull, len(reps)))
def t6():
    for sizes in ([1, 1], [2, 1], [2, 2]):
        raw, cl = census(sizes)
        reps = list(cl[True].values())
        for c in reps:
            dims = [1 + max(x[f] for x in c) for f in range(3)]
            fullf2 = bool(restrictions(c, 2)) if min(dims) >= 2 else False
            print('T6  group sizes %s, no PIM: %s  tight %s  dims %s  full over F_2: %s' % (sizes, sorted(c), is_tight(c), dims, fullf2))
def t7():
    rem = [(0, 4, 3), (3, 0, 2), (3, 2, 1), (0, 5, 2), (2, 0, 4), (2, 5, 0)]
    rest = [(0, 4, 3), (3, 0, 2), (0, 5, 2)]
    assert is_tight(rem)
    P = pims(rest); Q = pims(rem)
    assert [set(I) for I in P] == [{(0, 4, 3), (3, 0, 2)}]
    for x in ((2, 0, 4), (2, 5, 0)):
        assert not is_pim(rem, list(P[0]) + [x])
    assert {(0, 4, 3), (3, 2, 1), (2, 5, 0)} in [set(I) for I in Q]
    print('T7  round 696 example: tight; rest has exactly one PIM; neither cell of the cancellation group extends it;'
          ' the remainder has %d PIMs: %s' % (len(Q), [sorted(I) for I in Q]))

if set(tests) & set('123'):
    st = t12(); print('T1-T3', st); stamp('T1-T3 done')
if '4' in tests: t4()
if '5' in tests: t5(); stamp('T5 done')
if '6' in tests: t6()
if '7' in tests: t7()

def t8():
    tot = dict(tried=0, tight_clean=0, with_double=0, sel_ok=0, sel_shared=0, sel_shared_bad=0, sel_shared_inside=0, cross_shares=0)
    for q in (3, 5, 7):
        for trial in range(6000):
            d = rng.choice((3, 4, 5))
            # index multigraph: unicyclic components; start with a double edge on {0,1}, then pendant
            # edges / further structure: every new index k >= 2 is attached to a random earlier index.
            J = [(0, 1), (0, 1)] + [(rng.randrange(k), k) for k in range(2, d)]
            if rng.random() < 0.3 and d >= 4: J[2] = (2,); J[3] = (rng.randrange(3), 3)     # a loop (singleton group) instead
            bvecs = []; cvecs = []; cells = []; Drows = []
            for p, Jp in enumerate(J):
                if len(Jp) == 1:
                    i = Jp[0]; lam = rng.randrange(1, q); mu = rng.randrange(1, q)
                    b = [0] * d; c = [0] * d; b[i] = lam; c[i] = mu
                    cells.append([p, len(bvecs), len(cvecs)]); bvecs.append(tuple(b)); cvecs.append(tuple(c))
                    r = [0] * d; r[i] = lam * mu % q; Drows.append(r); continue
                i, j = Jp
                while True:
                    m = [rng.randrange(q) for _ in range(4)]            # b_x = (m0, m1), b_x' = (m2, m3) on (i, j)
                    det = (m[0] * m[3] - m[1] * m[2]) % q
                    if det: break
                al = [rng.randrange(1, q), rng.randrange(1, q)]
                inv = pow(det, q - 2, q)
                cx = [m[3] * al[0] * inv % q, -m[2] * al[1] * inv % q]
                cx2 = [-m[1] * al[0] * inv % q, m[0] * al[1] * inv % q]
                for bb, cc_ in ((m[0:2], cx), (m[2:4], cx2)):
                    b = [0] * d; c = [0] * d; b[i], b[j] = bb; c[i], c[j] = cc_
                    cells.append([p, len(bvecs), len(cvecs)]); bvecs.append(tuple(b)); cvecs.append(tuple(c))
                r = [0] * d; r[i], r[j] = al; Drows.append(r)
            # D invertible ?
            Mx = [r[:] for r in Drows]; ok = True
            for col in range(d):
                pr = next((r for r in range(col, d) if Mx[r][col]), None)
                if pr is None: ok = False; break
                Mx[col], Mx[pr] = Mx[pr], Mx[col]
                iv = pow(Mx[col][col], q - 2, q)
                for r in range(col + 1, d):
                    f = Mx[r][col] * iv % q
                    Mx[r] = [(a - f * b) % q for a, b in zip(Mx[r], Mx[col])]
            tot['tried'] += 1
            if not ok: continue
            # share values between cells of different groups with equal vectors (value degree <= 2, linear)
            n = len(cells); order = [(u, v) for u in range(n) for v in range(u) if cells[u][0] != cells[v][0]]
            rng.shuffle(order)
            deg = [[1] * n, [1] * n]
            for u, v in order:
                f = rng.choice((1, 2)); vec = bvecs if f == 1 else cvecs
                for f in (f, 3 - f):
                    vec = bvecs if f == 1 else cvecs
                    if deg[f - 1][u] == 1 and deg[f - 1][v] == 1 and vec[cells[u][f]] == vec[cells[v][f]] \
                       and cells[u][3 - f] != cells[v][3 - f] and rng.random() < 0.9:
                        cells[v][f] = cells[u][f]; deg[f - 1][u] = deg[f - 1][v] = 2; break
            Z = [tuple(x) for x in cells]
            if not is_tight(Z): continue
            tot['tight_clean'] += 1
            # verify from the definition: M_p diagonal with diagonal Drows[p]
            for p in range(d):
                for r in range(d):
                    for s in range(d):
                        val = sum(bvecs[x[1]][r] * cvecs[x[2]][s] for x in Z if x[0] == p) % q
                        assert val == (Drows[p][r] if r == s else 0)
            dbl = [(p, p2) for p in range(d) for p2 in range(p) if len(J[p]) == 2 and set(J[p]) == set(J[p2])]
            tot['with_double'] += bool(dbl)
            tot['cross_shares'] += any(x[f] == y[f] for x in Z for y in Z if x[0] > y[0] for f in (1, 2))
            for sig in itertools.permutations(range(d)):
                if not all(Drows[p][sig[p]] for p in range(d)): continue
                cov = [[x for x in Z if x[0] == p and bvecs[x[1]][sig[p]] * cvecs[x[2]][sig[p]] % q] for p in range(d)]
                assert all(cov)
                for S in itertools.product(*cov):
                    sh = [(u, v) for u in range(d) for v in range(u) if S[u][1] == S[v][1] or S[u][2] == S[v][2]]
                    if sh:
                        tot['sel_shared'] += 1
                        assert all(pair in dbl for pair in sh), ('shared value outside a double edge', Z, S)   # step (1)
                        continue
                    tot['sel_ok'] += 1
                    assert is_pim(Z, S), ('repaired R148 fails', q, Z, bvecs, cvecs, S)
                # Lemma DE: for each double edge some admissible pair of covers shares no value
            for p, p2 in dbl:
                i, j = J[p]; found = False
                for a_, b_ in ((i, j), (j, i)):
                    for x in Z:
                        for y in Z:
                            if x[0] == p and y[0] == p2 and bvecs[x[1]][a_] * cvecs[x[2]][a_] % q and bvecs[y[1]][b_] * cvecs[y[2]][b_] % q \
                               and x[1] != y[1] and x[2] != y[2]: found = True
                assert found, ('Lemma DE fails', q, Z)
            # original recipe of round 687 (c): any PIM of Z[{p, q}] on a double edge, covers elsewhere
            if dbl and d >= 3:
                p, p2 = dbl[0]
                sub = [x for x in Z if x[0] in (p, p2)]
                for sig in itertools.permutations(range(d)):
                    if not all(Drows[r][sig[r]] for r in range(d)): continue
                    cov = [[x for x in Z if x[0] == r and bvecs[x[1]][sig[r]] * cvecs[x[2]][sig[r]] % q] for r in range(d) if r not in (p, p2)]
                    for I in pims(sub):
                        for S in itertools.product(*cov):
                            tot['sel_shared_inside'] += 1
                            if not is_pim(Z, list(I) + list(S)): tot['sel_shared_bad'] += 1
    print('T8 ', tot)
if '8' in tests: t8(); stamp('T8 done')
print('ALL TESTS PASSED')
