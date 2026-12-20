#!/usr/bin/env python3
"""Audit run 327: pass 2 of rounds 674 to 684 of proofs/SLICE_STRENGTH_FQ_CLAUDE.md (rows 26c-21v, 26c-21w).
Written from the statements; imports no earlier script (gadget() re-implements the definition of round 644).
Needs two binaries:  FULL = build of audit_r674_r684_full_pass2.c  (all full restrictions over F_2)
                     QF2  = build of audit_r661_r672_qf2_pass2.c   (Q >= r from the definition, run 326)
Usage: python3 -u audit_r674_r684_pass2.py FULL QF2 [tests, e.g. 123456]
"""
import sys, random, itertools, subprocess, time
FULL, QF2 = sys.argv[1], sys.argv[2]
TESTS = sys.argv[3] if len(sys.argv) > 3 else "123456"
random.seed(327); T0 = time.time()
def stamp(): return "[%.0fs]" % (time.time() - T0)

def compress(Z):
    Z = sorted(set(Z)); maps = []
    for f in range(3):
        vals = sorted({x[f] for x in Z}); maps.append({v: i for i, v in enumerate(vals)})
    return [tuple(maps[f][x[f]] for f in range(3)) for x in Z]
def dims(Z): return [max(x[f] for x in Z) + 1 for f in range(3)]
def vdeg_ok(Z):
    for f in range(3):
        c = {}
        for x in Z:
            c[x[f]] = c.get(x[f], 0) + 1
            if c[x[f]] > 2: return False
    return True
def linear(Z): return all(sum(x[f] == y[f] for f in range(3)) <= 1 for x, y in itertools.combinations(Z, 2))
def groups(Z):
    g = {}
    for x in Z: g.setdefault(x[0], []).append(x)
    return g
def partner(Z, y, f):
    l = [u for u in Z if u != y and u[f] == y[f]]
    return l[0] if l else None
def induced(Z, I):
    if any(len({x[f] for x in I}) < len(I) for f in range(3)): return False
    box = [set(x[f] for x in I) for f in range(3)]; Is = set(I)
    return all(x in Is or not all(x[f] in box[f] for f in range(3)) for x in Z)
def selections(Z):
    g = groups(Z); return itertools.product(*[g[a] for a in sorted(g)])
def pims(Z): return [S for S in selections(Z) if induced(Z, S)]
def random_tight(d, nb, k):
    """cells (a, b, -a-b), a in a set of d integers, b in a set of nb integers: tight by construction"""
    As = random.sample(range(40), d); Bs = random.sample(range(40), nb); cells = set()
    while len(cells) < k: cells.add((random.choice(As), random.choice(Bs)))
    Z = compress([(a, b, -a - b) for a, b in cells])
    if dims(Z)[1] > dims(Z)[2]: Z = compress([(a, c, b) for a, b, c in Z])   # nb <= nc (cheaper enumeration)
    return Z
def random_vd2(dm, k, want_linear):
    Z = []
    for _ in range(80):
        x = tuple(random.randrange(n) for n in dm)
        if x in Z or not vdeg_ok(Z + [x]): continue
        if want_linear and not linear(Z + [x]): continue
        Z.append(x)
        if len(Z) == k: break
    if not Z: return None
    Z = compress(Z)
    if dims(Z)[1] > dims(Z)[2]: Z = compress([(a, c, b) for a, b, c in Z])
    return Z
def run_full(jobs, mode):
    s = []
    for Z in jobs:
        n = dims(Z); s.append("%d %d %d %d %d" % (mode, n[0], n[1], n[2], len(Z))); s += ["%d %d %d" % x for x in Z]
    out = subprocess.run([FULL], input="\n".join(s) + "\n", capture_output=True, text=True).stdout
    if mode == 0: return [int(t) for t in out.split()]
    res = []; cur = []
    for line in out.splitlines():
        if line.startswith("R"):
            l, r = line[1:].split("|"); cur.append(([int(t) for t in l.split()], [int(t) for t in r.split()]))
        elif line.startswith("E"): assert int(line.split()[1]) == len(cur); res.append(cur); cur = []
        else: res.append(None)
    return res
def run_qf2(jobs):
    s = []
    for Z, r in jobs:
        n = dims(Z); s.append("%d %d %d %d %d" % (n[0], n[1], n[2], r, len(Z))); s += ["%d %d %d" % x for x in Z]
    return [int(t) for t in subprocess.run([QF2], input="\n".join(s) + "\n", capture_output=True, text=True).stdout.split()]
def full_ok(Z):
    n = dims(Z); return n[0] <= 4 and min(n) == n[0] and n[0] * n[1] <= 20 and n[2] <= 10

# ------------------------------------------------------------------ T1: format reduction of round 675
def t1(N=120):
    jobs = []
    while len(jobs) < N:
        d = random.choice((2, 3))
        Z = random_tight(d, random.randint(d, 4), random.randint(d, 2 * d)) if random.random() < .6 else \
            random_vd2((d, random.randint(d, 4), random.randint(d, 5)), random.randint(d, 2 * d), random.random() < .5)
        n = dims(Z) if Z else [9, 9, 9]
        if not Z or not vdeg_ok(Z) or n[0] != d or min(n) < d or d * (d + n[1]) > 24: continue
        jobs.append(Z)
    a = run_full(jobs, 0); b = run_qf2([(Z, dims(Z)[0]) for Z in jobs])
    print("T1 round 675 format reduction: 'diagonal a-slices, D invertible' (enumeration of B) versus Q >= d from the definition"
          " (enumeration of A, B): %d supports, %d full, disagreements %d %s"
          % (N, sum(a), sum(x != y for x, y in zip(a, b)), stamp()))

# ------------------------------------------------------------------ T2: Lemma F (C676) with d = 3, 4; non-tight failures
def t2(N4=3000, N3=3000):
    for d, N in ((3, N3), (4, N4)):
        jobs = []
        while len(jobs) < N:
            Z = random_tight(d, random.randint(d, d + 1), random.randint(d, 2 * d))
            if vdeg_ok(Z) and dims(Z)[0] == d and full_ok(Z): jobs.append(Z)
        res = run_full(jobs, 0); f = sum(res); pim = [bool(pims(Z)) for Z in jobs]
        print("T2 Lemma F, tight, d = %d: %d supports, %d full, %d with a perfect induced matching, full without PIM: %d, PIM but not full: %d %s"
              % (d, N, f, sum(pim), sum(1 for r, q in zip(res, pim) if r and not q), sum(1 for r, q in zip(res, pim) if q and not r), stamp()))
    jobs = []
    while len(jobs) < 1500:
        d = random.choice((2, 3))
        Z = random_vd2((d, random.randint(d, 4), random.randint(d, 5)), random.randint(d, 2 * d), False)
        if Z and dims(Z)[0] == d and min(dims(Z)) == d: jobs.append(Z)
    res = run_full(jobs, 0); bad = [Z for Z, r in zip(jobs, res) if r and not pims(Z)]
    print("   arbitrary value-degree-2 supports (d <= 3): %d, full %d, full without PIM %d, of which linear: %d; example %s %s"
          % (len(jobs), sum(res), len(bad), sum(linear(Z) for Z in bad), bad[0] if bad else None, stamp()))

# ------------------------------------------------------------------ T3: every full restriction, d <= 3
def bits(v): return [i for i in range(4) if v >> i & 1]
def gf2_inv(D, d):
    M = [D[p] | (1 << (d + p)) for p in range(d)]        # row p: bits 0..d-1 = D[p][l], then identity
    for c in range(d):
        pv = next((r for r in range(c, d) if M[r] >> c & 1), None)
        if pv is None: return None
        M[c], M[pv] = M[pv], M[c]
        for r in range(d):
            if r != c and M[r] >> c & 1: M[r] ^= M[c]
    return [m >> d for m in M]                           # row i: bit p = (D^{-1})_{i,p}
def check_full(Z, bv, cv, idx, avals):
    """M_p diagonal for all p in avals and D invertible, on output indices idx. bv, cv: dict cell -> bit mask."""
    D = []
    for p in avals:
        row = 0
        for j in idx:
            for l in idx:
                e = 0
                for x in Z:
                    if x[0] == p: e ^= (bv[x] >> j & 1) & (cv[x] >> l & 1)
                if e and j != l: return None
                if e: row |= 1 << idx.index(j)
        D.append(row)
    if len(D) != len(idx): return None
    return D if gf2_inv(D, len(idx)) is not None else None
def t3(N=1500, dch=(2, 3, 3), nbmax=4, ncmax=6):
    st = dict(supports=0, full_supports=0, restrictions=0, sanity_fail=0, singletons=0, s1_fail=0, s2_checked=0, s2_fail=0,
              s3_fail=0, s3_zx_fail=0, s5_fail=0, s6=0, s6_fail=0, s6_cy_zero=0, s7=0, s7_fail=0, s8=0, s8_c_y_support_j_only=0,
              s8_t_alive=0, s8_fail=0, r680_fail=0, r680_sdr_count_fail=0, rank2_groups=0, rank1_pairs=0, cancellation_groups=0,
              w2d=0, w2d_fail=0, minweight_fail=0, strongF_fail=0, rowrep_cases=0, rowrep_ok=0, rowrep_iff_fail=0)
    jobs = []
    while len(jobs) < N:
        d = random.choice(dch)
        Z = random_tight(d, random.randint(d, nbmax), random.randint(d, 2 * d))
        n = dims(Z)
        if vdeg_ok(Z) and n[0] == d and min(n) == d and n[1] <= nbmax and n[2] <= ncmax: jobs.append(Z)
    allres = run_full(jobs, 1)
    for Z, res in zip(jobs, allres):
        st['supports'] += 1
        if not res: continue
        st['full_supports'] += 1
        d = dims(Z)[0]; g = groups(Z); P = pims(Z); minw = 99; idx = list(range(d))
        for Bc, Cr in res:
            st['restrictions'] += 1
            bv = {x: Bc[x[1]] for x in Z}
            cv = {x: sum(((Cr[l] >> x[2]) & 1) << l for l in range(d)) for x in Z}
            D = check_full(Z, bv, cv, idx, idx)
            if D is None: st['sanity_fail'] += 1; continue
            # ---- round 681: weight
            w = sum(bin(v).count('1') for v in Bc) + sum(bin(v).count('1') for v in Cr); minw = min(minw, w)
            if w == 2 * d:
                st['w2d'] += 1
                S = [x for x in Z if bv[x] and bv[x] == cv[x] and bin(bv[x]).count('1') == 1]
                if len(S) != d or not induced(Z, S): st['w2d_fail'] += 1
            # ---- round 678: pattern version
            if not any(any(all(bv[x] >> s[k] & cv[x] >> s[k] & 1 for k, x in enumerate(S)) for s in itertools.permutations(idx)) for S in P):
                st['strongF_fail'] += 1
            # ---- round 680: index structure
            J = {p: bits(D[p]) for p in idx}
            nperm = sum(all(s[p] in J[p] for p in idx) for s in itertools.permutations(idx))
            comp = list(range(d))                                  # union-find on output indices
            def find(a):
                while comp[a] != a: a = comp[a]
                return a
            for p in idx: comp[find(J[p][0])] = find(J[p][-1])
            expect = 1
            for r in set(find(a) for a in idx):
                V = [a for a in idx if find(a) == r]; E = [p for p in idx if find(J[p][0]) == r]
                if len(V) != len(E): st['r680_fail'] += 1
                # cycle of a unicyclic component: a loop iff peeling leaves ends at one vertex
                E2 = list(E); V2 = list(V)
                while True:
                    leaf = next((v for v in V2 if sum(v in J[p] for p in E2) == 1 and not any(J[p] == [v] for p in E2)), None)
                    if leaf is None: break
                    E2.remove(next(p for p in E2 if leaf in J[p])); V2.remove(leaf)
                if len(V2) >= 2: expect *= 2
            if nperm != expect: st['r680_sdr_count_fail'] += 1
            for p in idx:
                G = g[p]; Jm = sum(1 << a for a in J[p])
                if len(G) == 2:
                    x, x2 = G
                    if len(J[p]) == 2:
                        st['rank2_groups'] += 1
                        if any(v & ~Jm for v in (bv[x], bv[x2], cv[x], cv[x2])): st['r680_fail'] += 1
                    else:
                        st['rank1_pairs'] += 1
                        par = lambda u, v: u == 0 or v == 0 or u == v
                        if not (par(bv[x], bv[x2]) or par(cv[x], cv[x2])): st['r680_fail'] += 1
                        if any(v & ~Jm for v in (bv[x], bv[x2], cv[x], cv[x2])): st['cancellation_groups'] += 1
            # ---- round 682: row replacement
            Dinv = gf2_inv(D, d)
            for x in Z:
                y, wc = partner(Z, x, 1), partner(Z, x, 2)
                for i in idx:
                    st['rowrep_cases'] += 1
                    cols_c = [x[2]] + ([y[2]] if y else []); cols_b = [x[1]] + ([wc[1]] if wc else [])
                    Ccol = lambda c: sum(((Cr[l] >> c) & 1) << l for l in range(d))
                    a_ = all(Ccol(c) & ~(1 << i) == 0 for c in cols_c); b_ = all(Bc[b] & ~(1 << i) == 0 for b in cols_b)
                    c_ = bool(Dinv[i] >> x[0] & 1)
                    bv2 = {u: (bv[u] & ~(1 << i)) | ((u[1] == x[1]) << i) for u in Z}
                    cv2 = {u: (cv[u] & ~(1 << i)) | ((u[2] == x[2]) << i) for u in Z}
                    ok = check_full(Z, bv2, cv2, idx, idx) is not None
                    st['rowrep_ok'] += ok
                    if ok != (a_ and b_ and c_): st['rowrep_iff_fail'] += 1
            # ---- round 677, steps (1) to (8)
            for p in idx:
                if len(g[p]) != 1: continue
                x = g[p][0]; st['singletons'] += 1
                if bv[x] != cv[x] or bin(bv[x]).count('1') != 1: st['s1_fail'] += 1; continue
                i = bits(bv[x])[0]; ei = 1 << i; rest = [l for l in idx if l != i]
                y, wc = partner(Z, x, 1), partner(Z, x, 2)
                for u in (y, wc):
                    if u is not None:
                        st['s2_checked'] += 1
                        if len(g[u[0]]) != 2: st['s2_fail'] += 1
                if y and wc and y[0] == wc[0]: st['s3_fail'] += 1
                others = [q for q in idx if q != p]
                Z1 = [u for u in Z if u not in (x, y, wc)]
                if d > 1 and (sorted(set(u[0] for u in Z1)) != others or check_full(Z1, bv, cv, rest, others) is None): st['s3_fail'] += 1
                Zx = [u for u in Z if u != x]
                if d > 1 and check_full(Zx, bv, cv, rest, others) is None: st['s3_zx_fail'] += 1
                # (5): Z'' = delete every b- or c-value whose vector is a multiple of e_i (0 included)
                Z2 = [u for u in Z if bv[u] & ~ei and cv[u] & ~ei]
                if d > 1 and (sorted(set(u[0] for u in Z2)) != others or check_full(Z2, bv, cv, rest, others) is None): st['s5_fail'] += 1
                g2 = groups(Z2)
                for (yy, v1, v2, f2) in ((y, bv, cv, 2), (wc, cv, bv, 1)):
                    if yy is None or len(g[yy[0]]) != 2: continue
                    y2 = next(u for u in g[yy[0]] if u != yy); st['s6'] += 1
                    okk = v1[y2] & ~ei != 0 and bin(v2[y2]).count('1') == 1 and v2[y2] != ei
                    if okk:
                        ej = v2[y2]
                        okk = v1[y2] & ~(ei | ej) == 0 and v1[y2] & ej and v2[yy] & ~(ei | ej) == 0 \
                              and ((v2[yy] & ~ei == 0) == (v1[y2] & ei == 0))
                    if not okk: st['s6_fail'] += 1; continue
                    if v2[yy] == 0: st['s6_cy_zero'] += 1
                    t = partner(Z, yy, f2)
                    if v1[y2] & ei == 0:
                        st['s7'] += 1
                        if t is not None and t in Z2: st['s7_fail'] += 1
                    else:
                        st['s8'] += 1
                        if not v2[yy] & ej: st['s8_fail'] += 1
                        if not v2[yy] & ei: st['s8_c_y_support_j_only'] += 1
                        if t is not None and t in Z2:
                            st['s8_t_alive'] += 1
                            if len(g2[t[0]]) != 2: st['s8_fail'] += 1
        if (minw == 2 * d) != bool(P): st['minweight_fail'] += 1
    print("T3 every full restriction (B, C) over F_2 of %d random tight value-degree-2 supports (d in %s, nb <= %d, nc <= %d):" % (N, sorted(set(dch)), nbmax, ncmax))
    for k, v in st.items(): print("     %-28s %d" % (k, v))
    print("  ", stamp())

# ------------------------------------------------------------------ T4: R146 exhaustive in [3]^3 and [2]x[4]x[4]
def t4():
    for dm in ((3, 3, 3), (2, 4, 4)):
        cells = list(itertools.product(*[range(n) for n in dm])); nsup = nsel = bad = 0
        def rec(start, Z):
            nonlocal nsup, nsel, bad
            if Z:
                nsup += 1
                E = set()
                for u, v in itertools.combinations(Z, 2):
                    if u[1] == v[1] or u[2] == v[2]: E.add((u, v))
                for y in Z:
                    u, v = partner(Z, y, 1), partner(Z, y, 2)
                    if u is not None and v is not None: E.add((u, v)); E.add((v, u))
                for S in selections(Z):
                    nsel += 1
                    if induced(Z, S) != (not any((u, v) in E for u in S for v in S)): bad += 1
            for k in range(start, len(cells)):
                Z2 = Z + [cells[k]]
                if vdeg_ok(Z2) and all(sum(cells[k][f] == y[f] for f in range(3)) <= 1 for y in Z): rec(k + 1, Z2)
        rec(0, [])
        print("T4 R146, ALL linear value-degree-2 supports inside %s: %d supports, %d selections, disagreements %d %s" % (dm, nsup, nsel, bad, stamp()))

# ------------------------------------------------------------------ T5: round 679, 'Hall type' versus 'no system with distinct b- and c-values'
def hall(Z, f):
    g = groups(Z); A = sorted(g)
    return all(len({x[f] for p in Ps for x in g[p]}) >= len(Ps) for k in range(1, len(A) + 1) for Ps in itertools.combinations(A, k))
def slice_cover(Z):
    vals = sorted({(f, x[f]) for x in Z for f in range(3)})
    for k in range(len(vals) + 1):
        for V in itertools.combinations(vals, k):
            if all(any((f, x[f]) in V for f in range(3)) for x in Z): return k
def t5(N=6000):
    Z0 = [(0, 0, 0), (0, 2, 2), (1, 0, 1), (1, 1, 0), (2, 2, 3), (2, 3, 2)]
    lab = [{0: 0, 1: 10, 2: 100}, {0: 1, 1: -9, 2: 5, 3: -95}, {0: -1, 1: -11, 2: -5, 3: -105}]
    print("T5 round 679. Example Z0 =", Z0)
    print("   tight (labels sum to 0 on Z0, injective per factor):", all(lab[0][a] + lab[1][b] + lab[2][c] == 0 for a, b, c in Z0),
          "| value degree <= 2:", vdeg_ok(Z0), "| linear:", linear(Z0))
    sysd = [S for S in selections(Z0) if all(len({x[f] for x in S}) == 3 for f in (1, 2))]
    print("   systems with distinct b- and c-values: %d | Hall in b: %s, in c: %s | slice covering number: %d (d = 3) | full over F_2 (enumeration): %d, by definition (QF2): %d"
          % (len(sysd), hall(Z0, 1), hall(Z0, 2), slice_cover(Z0), run_full([Z0], 0)[0], run_qf2([(Z0, 3)])[0]))
    cnt = dict(supports=0, no_system=0, no_system_but_Hall=0, of_these_cover_d=0, of_these_full=0); jobs = []
    while cnt['supports'] < N:
        d = random.choice((2, 3, 4)); Z = random_tight(d, random.randint(d, d + 1), random.randint(d, 2 * d))
        if not (vdeg_ok(Z) and dims(Z)[0] == d and full_ok(Z)): continue
        cnt['supports'] += 1
        if any(all(len({x[f] for x in S}) == d for f in (1, 2)) for S in selections(Z)): continue
        cnt['no_system'] += 1
        if hall(Z, 1) and hall(Z, 2):
            cnt['no_system_but_Hall'] += 1; jobs.append(Z)
            if slice_cover(Z) >= d: cnt['of_these_cover_d'] += 1
    cnt['of_these_full'] = sum(run_full(jobs, 0)) if jobs else 0
    print("   random tight supports (d <= 4):", cnt, stamp())

# ------------------------------------------------------------------ T6: padding obstruction of round 676 on R136 gadgets
def gadget(clauses):
    occ = {}
    for ci, cl in enumerate(clauses):
        for i, (v, s) in enumerate(cl): occ.setdefault(v, []).append((ci, i, s))
    edges = []
    for v, L in occ.items():
        n = 4 * len(L); free = {}
        for j, (ci, i, s) in enumerate(L):
            t = 4 * j + 1 if s else 4 * j; free[t] = i; edges.append((("c", ci), ("v", v, t), i))
        col = [None] * n
        def ok(t):
            a, b = col[(t - 1) % n], col[t]
            return a is None or b is None or (a != b and (t not in free or free[t] not in (a, b)))
        def rec(t):
            if t == n: return ok(0)
            order = [0, 1, 2]; random.shuffle(order)
            for c in order:
                col[t] = c
                if ok(t) and rec(t + 1): return True
            col[t] = None; return False
        assert rec(0)
        for t in range(n): edges.append((("v", v, t), ("v", v, (t + 1) % n), col[t]))
    cells = sorted({e[0] for e in edges} | {e[1] for e in edges}, key=str)
    val = {c: [None] * 3 for c in cells}; cnt = [0, 0, 0]
    for x, y, c in edges:
        assert val[x][c] is None and val[y][c] is None
        val[x][c] = val[y][c] = cnt[c]; cnt[c] += 1
    U = [sum(1 for x in cells if x[0] == "v" and val[x][c] is None) for c in range(3)]
    for x in cells:
        for c in range(3):
            if val[x][c] is None: val[x][c] = cnt[c]; cnt[c] += 1
    return cnt, sum(2 * len(L) for L in occ.values()), U
def t6(N=300):
    bad = bad2 = u0 = 0; mind = {}; fm = set()
    for _ in range(N):
        nv = random.randint(3, 5); m = random.randint(1, 6)
        cl = [[(v, random.random() < .5) for v in random.sample(range(nv), 3)] for _ in range(m)]
        dm, T, U = gadget(cl)
        if m == 1: fm.add(tuple(sorted(dm)))
        for c in range(3):
            if 2 * dm[c] != 2 * T + U[c] + m: bad += 1             # d_c = T + (U_c + m) / 2, U_c = cycle cells with no colour-c edge
            if U[c] == 0: u0 += 1
            if dm[c] < T + (m + 1) // 2: bad2 += 1                 # d_c >= T + ceil(m / 2)
        mind[m] = min(mind.get(m, 99), min(dm) - T)
    print("T6 round 676 padding obstruction on %d R136 gadgets (random proper colourings): d_colour = T + (U_colour + m) / 2 violated %d times, cases with U_colour = 0 (no cycle cell with a private value of that colour): %d,"
          " d_colour >= T + ceil(m / 2) violated %d times; smallest (min dimension - T) seen per number of clauses m: %s; one-clause formats: %s %s"
          % (N, bad, u0, bad2, sorted(mind.items()), sorted(fm), stamp()))

def t6b():
    cl = [[(0, True), (1, True), (2, True)], [(0, False), (3, True), (4, True)]]; seen = set()
    for _ in range(4000):
        dm, T, U = gadget(cl)
        for c in range(3): seen.add((dm[c] - T, U[c]))
    print("   two clauses whose first literals are x0 and not-x0 (T = 12), 4000 random colourings: pairs (d_colour - T, U_colour) seen:", sorted(seen), stamp())

for ch, fn in (("1", t1), ("2", t2), ("3", t3), ("4", t4), ("5", t5), ("6", t6), ("6", t6b), ("7", lambda: t3(40, (4,), 4, 5))):
    if ch in TESTS: fn()
