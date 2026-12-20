#!/usr/bin/env python3
"""Second AI audit, run 324, pass 2 of proofs/SLICE_STRENGTH_FQ_CLAUDE.md lines 1012 to 1075
(rounds 639 to 644: R135, F055, C642 reformulation, round 643 (i), (ii), R136).

Everything is built from the statements in the proof file; no author program and no
pass 1 script is imported.  Python 3 standard library only.  Run time about 1 minute.

  python3 audits/scripts/audit_r639_r644_pass2.py
"""
import itertools, random, sys
from fractions import Fraction

random.seed(324)

# ------------------------------------------------------------------ basic tools
def is_tight(Z):
    """Z tight iff the linear system alpha(a)+beta(b)+gamma(c)=0 (cells of Z) has a solution
    that is injective on each coordinate; over Q this holds iff for every pair of distinct
    values of one coordinate the difference of the two labels is not identically 0 on the
    solution space (a rational vector space is not a finite union of proper subspaces)."""
    var = {}
    for cell in Z:
        for f in range(3):
            var.setdefault((f, cell[f]), len(var))
    n = len(var)
    rows = []
    for cell in Z:
        r = [Fraction(0)] * n
        for f in range(3):
            r[var[(f, cell[f])]] += 1
        rows.append(r)
    # reduced row echelon form
    piv = []
    rk = 0
    for c in range(n):
        p = next((i for i in range(rk, len(rows)) if rows[i][c] != 0), None)
        if p is None:
            continue
        rows[rk], rows[p] = rows[p], rows[rk]
        inv = 1 / rows[rk][c]
        rows[rk] = [x * inv for x in rows[rk]]
        for i in range(len(rows)):
            if i != rk and rows[i][c] != 0:
                m = rows[i][c]
                rows[i] = [x - m * y for x, y in zip(rows[i], rows[rk])]
        piv.append(c)
        rk += 1
    free = [c for c in range(n) if c not in piv]
    # value of variable v as a linear form in the free variables
    form = {}
    for c in free:
        form[c] = tuple(1 if d == c else 0 for d in free)
    for i, c in enumerate(piv):
        form[c] = tuple(-rows[i][d] for d in free)
    for (f, a), i in var.items():
        for (g, b), j in var.items():
            if f == g and i < j and form[i] == form[j]:
                return False
    return True


def nu_ind(Z):
    """largest induced matching of the support, from the definition."""
    Z = sorted(Z)
    Zs = set(Z)
    best = 0

    def rec(i, S):
        nonlocal best
        if len(S) + (len(Z) - i) <= best:
            return
        if i == len(Z):
            box = [set(c[f] for c in S) for f in range(3)]
            if all(c in S or not all(c[f] in box[f] for f in range(3)) for c in Zs):
                best = max(best, len(S))
            return
        c = Z[i]
        if all(c[f] != d[f] for d in S for f in range(3)):
            rec(i + 1, S + [c])
        rec(i + 1, S)

    rec(0, [])
    return best


def in_slice_or_star(Z, dims):
    for f in range(3):
        if len(set(c[f] for c in Z)) <= 1:
            return True
    for x in itertools.product(*[range(d) for d in dims]):
        if all(sum(c[f] == x[f] for f in range(3)) >= 2 for c in Z):
            return True
    return False


def T1(Z):
    return all(sum(a[f] == b[f] for f in range(3)) <= 1 for a, b in itertools.combinations(Z, 2))


def has_fano(Z):
    Zs = set(Z)
    for e in Z:
        for h in Z:
            # e=(x1,x2,e3), h=(f1,g2,e3): same third coordinate, others differ
            for k in range(3):
                i, j = [f for f in range(3) if f != k]
                if e[k] == h[k] and e[i] != h[i] and e[j] != h[j]:
                    for x3 in set(c[k] for c in Z):
                        if x3 == e[k]:
                            continue
                        a = [0, 0, 0]; a[i], a[j], a[k] = h[i], e[j], x3
                        b = [0, 0, 0]; b[i], b[j], b[k] = e[i], h[j], x3
                        if tuple(a) in Zs and tuple(b) in Zs:
                            return True
    return False


# ------------------------------------------------------------------ test 1: Lemma A
def test_lemma_A():
    print("== Test 1: Lemma A of R135 (nu_ind <= 1 on a tight support => slice or star)")
    for dims in [(3, 3, 3), (3, 3, 4)]:
        cells = list(itertools.product(*[range(d) for d in dims]))
        tot = t12 = tight = small = bad = bad12 = 0
        nontight12 = 0

        def rec(i, Z):
            nonlocal tot, t12, tight, small, bad, bad12, nontight12
            if i == len(cells):
                if not Z:
                    return
                tot += 1
                fano = has_fano(Z)
                if fano:
                    return
                t12 += 1
                tg = is_tight(Z)
                if not tg:
                    nontight12 += 1
                else:
                    tight += 1
                if nu_ind(Z) <= 1:
                    ok = in_slice_or_star(Z, dims)
                    if tg:
                        small += 1
                        bad += (not ok)
                    bad12 += (not ok)
                return
            c = cells[i]
            if all(sum(c[f] == d[f] for f in range(3)) <= 1 for d in Z):
                rec(i + 1, Z + [c])
            rec(i + 1, Z)

        rec(0, [])
        print(f"  format {dims}: supports with (T1): {tot}; with (T1),(T2): {t12}; tight: {tight}; "
              f"(T1),(T2) but not tight: {nontight12}")
        print(f"    tight with nu_ind <= 1: {small}, not in a slice or star: {bad}; "
              f"all (T1),(T2) supports with nu_ind <= 1 not in a slice or star: {bad12}")
        assert bad == 0 and bad12 == 0
    # random constant-sum supports in [5]^3 (tight by construction: labels a, b, c - s)
    cnt = small = 0
    while small < 400:
        s = random.randint(3, 9)
        plane = [c for c in itertools.product(range(5), repeat=3) if sum(c) == s]
        Z = random.sample(plane, min(len(plane), random.randint(2, 7)))
        cnt += 1
        assert T1(Z) and not has_fano(Z) and is_tight(Z)
        if nu_ind(Z) <= 1:
            small += 1
            assert in_slice_or_star(Z, (5, 5, 5)), Z
    print(f"  random constant-sum supports in [5]^3: {cnt} drawn (all tight by the rank test), "
          f"{small} with nu_ind <= 1, all in a slice or a star")
    # the Fano quadruple is the sharp exception
    F = [(0, 0, 1), (1, 0, 0), (0, 1, 0), (1, 1, 1)]
    print(f"  control: Fano quadruple: T1 {T1(F)}, has_fano {has_fano(F)}, tight {is_tight(F)}, "
          f"nu_ind {nu_ind(F)}, slice or star {in_slice_or_star(F, (2, 2, 2))}")
    assert T1(F) and has_fano(F) and not is_tight(F) and nu_ind(F) == 1 and not in_slice_or_star(F, (2, 2, 2))


# ------------------------------------------------------------------ test 2: Lemma B
def test_lemma_B():
    print("== Test 2: Lemma B of R135 (no 2x2x2 tensor x(x)y(x)u + x(x)v(x)z + w(x)y(x)z is equivalent to <2>)")
    for p in (2, 3):
        vecs = list(itertools.product(range(p), repeat=2))
        gl = [(a, b, c, d) for a in range(p) for b in range(p) for c in range(p) for d in range(p)
              if (a * d - b * c) % p]
        # orbit of <2>: sum_i g1 e_i (x) g2 e_i (x) g3 e_i, columns of g
        def cols(g):
            return ((g[0], g[2]), (g[1], g[3]))
        orbit = set()
        for g1 in gl:
            c1 = cols(g1)
            for g2 in gl:
                c2 = cols(g2)
                for g3 in gl:
                    c3 = cols(g3)
                    t = tuple((c1[0][i] * c2[0][j] * c3[0][k] + c1[1][i] * c2[1][j] * c3[1][k]) % p
                              for i in range(2) for j in range(2) for k in range(2))
                    orbit.add(t)
        n = hit = 0
        rk1 = [[tuple(a[i] * b[j] % p for i in range(2) for j in range(2)) for b in vecs] for a in vecs]
        idx = {v: i for i, v in enumerate(vecs)}
        for x in vecs:
            for y in vecs:
                for z in vecs:
                    for u in vecs:
                        for v in vecs:
                            P = [(s + t) % p for s, t in zip(rk1[idx[y]][idx[u]], rk1[idx[v]][idx[z]])]
                            R = rk1[idx[y]][idx[z]]
                            for w in vecs:
                                t = tuple((x[i] * P[m] + w[i] * R[m]) % p for i in range(2) for m in range(4))
                                n += 1
                                hit += t in orbit
        print(f"  F_{p}: orbit of <2> has {len(orbit)} tensors; star-form tensors tested {n}; in the orbit: {hit}")
        assert hit == 0
        assert tuple(1 if i == j == k else 0 for i in range(2) for j in range(2) for k in range(2)) in orbit


# ------------------------------------------------------------------ test 3: F055 and the degree-3 example
def restrict(Z, fa, fb, fc):
    """integer tensor sum over cells of fa(a) (x) fb(b) (x) fc(c); fa: value -> vector."""
    out = {}
    for (a, b, c) in Z:
        for i, xa in enumerate(fa[a]):
            if xa:
                for j, xb in enumerate(fb[b]):
                    if xb:
                        for k, xc in enumerate(fc[c]):
                            if xc:
                                out[(i, j, k)] = out.get((i, j, k), 0) + xa * xb * xc
    return {k: v for k, v in out.items() if v}


def rank2(rows):
    rows = list(rows); r = 0
    while rows:
        x = rows.pop()
        if x:
            r += 1
            lb = x & -x
            rows = [y ^ x if y & lb else y for y in rows]
    return r


def Qge3_F2(Z, dims):
    """Q >= 3 over F_2 for a support with dims[0] = 3: kernel subspaces of dimension dims[f]-3
    in coordinates 2 and 3 (complement maps), quotient equivalent to <3>."""
    assert dims[0] == 3

    def maps(n):
        # all surjective maps F_2^n -> F_2^3 up to GL_3 on the target = all 3-dim row spaces;
        # enumerate reduced echelon 3 x n matrices
        res = set()
        for rows in itertools.combinations(range(1, 2 ** n), 3):
            if rank2(rows) == 3:
                # canonical: span
                span = set()
                for m in range(8):
                    v = 0
                    for t in range(3):
                        if m >> t & 1:
                            v ^= rows[t]
                    span.add(v)
                res.add(frozenset(span))
        out = []
        for s in res:
            basis = []
            for v in sorted(s):
                if v and rank2(basis + [v]) > len(basis):
                    basis.append(v)
            out.append(basis)
        return out

    MB, MC = maps(dims[1]), maps(dims[2])
    for B in MB:
        for C in MC:
            # slices along coordinate 1: 3 matrices 3x3 as 9-bit masks
            sl = [0, 0, 0]
            for (a, b, c) in Z:
                for j in range(3):
                    if B[j] >> b & 1:
                        for k in range(3):
                            if C[k] >> c & 1:
                                sl[a] ^= 1 << (3 * j + k)
            if rank2(sl) < 3:
                continue
            ones = []
            for m in range(1, 8):
                v = 0
                for t in range(3):
                    if m >> t & 1:
                        v ^= sl[t]
                rows = [(v >> (3 * j)) & 7 for j in range(3)]
                if rank2(rows) == 1:
                    ones.append(v)
            if len(ones) == 3:
                v = ones[0] ^ ones[1] ^ ones[2]
                if rank2([(v >> (3 * j)) & 7 for j in range(3)]) == 3:
                    return True
    return False


def test_F055():
    print("== Test 3: F055 (round 641) and the degree-3 example of round 642")
    H = [(0, 2, 3), (0, 4, 1), (1, 3, 1), (2, 4, 0), (3, 0, 1)]
    nu = max(len(S) for r in range(1, 6) for S in itertools.combinations(H, r)
             if all(a[f] != b[f] for a, b in itertools.combinations(S, 2) for f in range(3)))
    print(f"  H tight: {is_tight(H)}; nu_ind = {nu_ind(H)}; nu = {nu}")
    assert is_tight(H) and nu_ind(H) == 2 and nu == 3
    # functionals: a: (a3, a2, a0 - a1), b: (b0, b3 + b4, b2), c: (c1, c0, c3)
    fa = {0: (0, 0, 1), 1: (0, 0, -1), 2: (0, 1, 0), 3: (1, 0, 0)}
    fb = {0: (1, 0, 0), 2: (0, 0, 1), 3: (0, 1, 0), 4: (0, 1, 0)}
    fc = {0: (0, 1, 0), 1: (1, 0, 0), 3: (0, 0, 1)}
    for coeff_desc, T in [("all coefficients 1", H)]:
        R = restrict(T, fa, fb, fc)
        print(f"  restriction of the 0/1 tensor of H over Z ({coeff_desc}): {sorted(R.items())}")
        assert R == {(0, 0, 0): 1, (1, 1, 1): 1, (2, 2, 2): 1}
    # arbitrary nonzero coefficients: scale a0 - a1 to c2 a0 - c1 a1 with c1, c2 the coefficients of
    # the two cancelling cells (0,4,1), (1,3,1): the cancellation survives, diagonal entries nonzero.
    print("  with coefficients t1..t5: a-functional t3*a0 - t2*a1 (t2 = coeff of (0,4,1), t3 of (1,3,1)) "
          "cancels the two extra cells; diagonal entries t5, t4, t1*t3: nonzero, so Q = 3 for every "
          "coefficient choice over every field (remark, hand check)")
    E = [(0, 3, 1), (1, 1, 2), (2, 2, 0), (1, 0, 3), (1, 2, 1)]
    q3 = Qge3_F2(E, (3, 4, 4))
    print(f"  degree-3 example of round 642: tight {is_tight(E)}, nu_ind {nu_ind(E)}, Q_F2 >= 3: {q3}")
    assert is_tight(E) and nu_ind(E) == 2 and q3
    # control for Qge3_F2: a support with Q = 2
    C = [(0, 0, 0), (1, 1, 1), (2, 2, 2), (0, 1, 2), (1, 2, 0), (2, 0, 1)]
    Wm = [(0, 0, 1), (0, 1, 0), (1, 0, 0), (2, 2, 2)]
    print(f"  controls of the Q >= 3 test: W + point (Q = 2): {Qge3_F2(Wm, (3, 3, 3))}; "
          f"<3>: {Qge3_F2([(0,0,0),(1,1,1),(2,2,2)], (3, 3, 3))}")
    assert not Qge3_F2(Wm, (3, 3, 3)) and Qge3_F2([(0, 0, 0), (1, 1, 1), (2, 2, 2)], (3, 3, 3))


# ------------------------------------------------------------------ cell graphs
def support_of_graph(nv, edges):
    """edges: list of (u, v, colour in 0..2); returns list of cells (one per vertex)."""
    cell = [[None] * 3 for _ in range(nv)]
    cnt = [0, 0, 0]
    for (u, v, f) in edges:
        assert cell[u][f] is None and cell[v][f] is None, "colouring not proper"
        cell[u][f] = cell[v][f] = cnt[f]; cnt[f] += 1
    for u in range(nv):
        for f in range(3):
            if cell[u][f] is None:
                cell[u][f] = cnt[f]; cnt[f] += 1
    return [tuple(c) for c in cell]


def graph_opts(nv, edges):
    """(max non-surrounding independent set, max over independent I of |I| - s(I))."""
    adj = [set() for _ in range(nv)]
    for (u, v, f) in edges:
        adj[u].add(v); adj[v].add(u)
    best1 = best2 = 0
    for m in range(1 << nv):
        S = [u for u in range(nv) if m >> u & 1]
        if any(v in adj[u] for u in S for v in S):
            continue
        s = sum(1 for u in range(nv) if not m >> u & 1 and len(adj[u]) == 3 and all(m >> v & 1 for v in adj[u]))
        if s == 0:
            best1 = max(best1, len(S))
        best2 = max(best2, len(S) - s)
    return best1, best2


def random_coloured_graph(nv):
    edges = []; used = [set() for _ in range(nv)]; pairs = set()
    for _ in range(random.randint(nv, 3 * nv)):
        u, v = random.sample(range(nv), 2)
        if (min(u, v), max(u, v)) in pairs:
            continue
        free = [f for f in range(3) if f not in used[u] and f not in used[v]]
        if free:
            f = random.choice(free)
            edges.append((u, v, f)); used[u].add(f); used[v].add(f); pairs.add((min(u, v), max(u, v)))
    return edges


def test_reformulation():
    print("== Test 4: graph reformulation of round 642 and items (i), (ii) of round 643")
    n = n3 = ntight = 0
    for _ in range(400):
        nv = random.randint(4, 11)
        edges = random_coloured_graph(nv)
        Z = support_of_graph(nv, edges)
        assert len(set(Z)) == nv
        a, b = graph_opts(nv, edges)
        c = nu_ind(Z)
        assert a == b == c, (edges, a, b, c)
        n += 1
        deg = [0] * nv
        for (u, v, f) in edges:
            deg[u] += 1; deg[v] += 1
        n3 += any(d == 3 for d in deg)
        ntight += is_tight(Z)
    print(f"  {n} random properly 3-edge-coloured simple subcubic graphs ({n3} with a degree-3 vertex, "
          f"{ntight} with tight support): nu_ind (definition) = max non-surrounding independent set "
          f"= max_I (|I| - s(I)) in all cases")
    print("  (the identities do not use tightness; simple graph = two cells share at most one value = (T1))")


# ------------------------------------------------------------------ R136
def build_r136(nvar, clauses):
    """clauses: list of 3 literals (var, sign) with distinct variables; sign True = positive.
    Returns (number of vertices, edges without colours as (u, v, kind), cycles, attach, clause vertices)."""
    occ = {x: [] for x in range(nvar)}
    for ci, cl in enumerate(clauses):
        for li, (x, sg) in enumerate(cl):
            occ[x].append((ci, li, sg))
    base = {}; nv = 0; cycles = {}
    for x in range(nvar):
        k = len(occ[x])
        if k == 0:
            continue
        base[x] = nv; cycles[x] = (nv, 4 * k); nv += 4 * k
    attach = {}  # (ci, li) -> (x, position on the cycle)
    for x in occ:
        for j, (ci, li, sg) in enumerate(occ[x]):
            attach[(ci, li)] = (x, 4 * j + 1 if sg else 4 * j)
    cv = {}
    for ci in range(len(clauses)):
        cv[ci] = nv; nv += 1
    return nv, cycles, attach, cv


def colour_r136(nv, cycles, attach, cv):
    """proper 3-edge-colouring as in the text: free colour at the attachment of the i-th literal is i."""
    forb = {}
    for (ci, li), (x, pos) in attach.items():
        forb[(x, pos)] = li
    edges = []
    for x, (b, L) in cycles.items():
        col = [None] * L  # col[i] = colour of edge (i, i+1 mod L)

        def ok(i, c):
            # edge i joins vertices i and i+1
            for v in (i, (i + 1) % L):
                if forb.get((x, v)) == c:
                    return False
            if col[(i - 1) % L] == c or col[(i + 1) % L] == c:
                return False
            return True

        def rec(i):
            if i == L:
                return True
            for c in range(3):
                if ok(i, c):
                    col[i] = c
                    if rec(i + 1):
                        return True
                    col[i] = None
            return False

        assert rec(0), "no colouring"
        for i in range(L):
            edges.append((b + i, b + (i + 1) % L, col[i]))
    for (ci, li), (x, pos) in attach.items():
        edges.append((cv[ci], cycles[x][0] + pos, li))
    return edges


def cycle_best(L, status):
    """max independent set of the cycle 0..L-1; status[v] in {0 free, 1 out, 2 out and an outside
    cycle neighbour}; returns -inf if infeasible."""
    NEG = -10 ** 9
    best = NEG

    def okv(v, xm, x, xp):
        s = status.get(v, 0)
        if s >= 1 and x:
            return False
        if s == 2 and xm and xp:
            return False
        return True

    for x0 in (0, 1):
        for x1 in (0, 1):
            if x0 and x1:
                continue
            dp = {(x0, x1): x0 + x1}
            for i in range(2, L):
                nd = {}
                for (a, b), val in dp.items():
                    for c in (0, 1):
                        if b and c:
                            continue
                        if not okv(i - 1, a, b, c):
                            continue
                        key = (b, c)
                        if nd.get(key, NEG) < val + c:
                            nd[key] = val + c
                dp = nd
            for (a, b), val in dp.items():
                if b and x0:
                    continue
                if okv(L - 1, a, b, x0) and okv(0, b, x0, x1):
                    best = max(best, val)
    return best


def opt_r136(nvar, clauses):
    """exact maximum non-surrounding independent set of the R136 graph: enumerate, for every clause,
    'clause vertex in S' (state 3) or 'not in S, witness literal i outside S' (state i)."""
    nv, cycles, attach, cv = build_r136(nvar, clauses)
    m = len(clauses)
    memo = {}
    best = -1
    xs = sorted(cycles)
    att_by_x = {x: sorted((pos, ci, li) for (ci, li), (y, pos) in attach.items() if y == x) for x in xs}
    for states in itertools.product(range(4), repeat=m):
        tot = sum(1 for s in states if s == 3)
        feas = True
        for x in xs:
            pat = tuple(2 if states[ci] == 3 else (1 if states[ci] == li else 0) for (pos, ci, li) in att_by_x[x])
            key = (x, pat)
            if key not in memo:
                st = {pos: p for (pos, ci, li), p in zip(att_by_x[x], pat) if p}
                memo[key] = cycle_best(cycles[x][1], st)
            v = memo[key]
            if v < 0:
                feas = False; break
            tot += v
        if feas:
            best = max(best, tot)
    return best


def satisfiable(nvar, clauses):
    for a in itertools.product((False, True), repeat=nvar):
        if all(any(a[x] == sg for (x, sg) in cl) for cl in clauses):
            return True
    return False


def brute_graph_opt(nv, edges):
    adj = [set() for _ in range(nv)]
    for (u, v, f) in edges:
        adj[u].add(v); adj[v].add(u)
    best = 0
    inS = [False] * nv

    def rec(i, size):
        nonlocal best
        if size + (nv - i) <= best:
            return
        if i == nv:
            if all(inS[u] or len(adj[u]) < 3 or not all(inS[v] for v in adj[u]) for u in range(nv)):
                best = max(best, size)
            return
        if not any(inS[v] for v in adj[i]):
            inS[i] = True; rec(i + 1, size + 1); inS[i] = False
        rec(i + 1, size)

    rec(0, 0)
    return best


def test_r136():
    print("== Test 5: R136 (reduction from 3-SAT), instances built from the text")
    # (a) validation of the exact solver against plain enumeration, and of nu_ind from the support
    one = [[(0, True), (1, True), (2, True)]]
    nv, cycles, attach, cv = build_r136(3, one)
    edges = colour_r136(nv, cycles, attach, cv)
    Z = support_of_graph(nv, edges)
    dims = tuple(max(c[f] for c in Z) + 1 for f in range(3))
    deg2 = all(sum(1 for c in Z if c[f] == v) <= 2 for f in range(3) for v in range(dims[f]))
    print(f"  one-clause gadget: {nv} cells, format {dims}, degree <= 2: {deg2}, tight: {is_tight(Z)}, "
          f"nu_ind from the definition: {nu_ind(Z)}, solver: {opt_r136(3, one)}, enumeration on the graph: "
          f"{brute_graph_opt(nv, edges)}")
    assert nv == 13 and sorted(dims) == [7, 8, 9] and deg2 and is_tight(Z)
    assert nu_ind(Z) == opt_r136(3, one) == brute_graph_opt(nv, edges) == 6
    nval = 0
    for _ in range(40):
        nvar = random.randint(3, 4)
        cl = []
        for _ in range(random.randint(1, 3)):
            vs = random.sample(range(nvar), 3)
            cl.append([(x, random.random() < 0.5) for x in vs])
        nv, cycles, attach, cv = build_r136(nvar, cl)
        edges = colour_r136(nv, cycles, attach, cv)
        assert opt_r136(nvar, cl) == brute_graph_opt(nv, edges)
        nval += 1
    print(f"  exact solver (clause states x cycle DP) = plain enumeration on {nval} random gadgets with 1 to 3 clauses")

    # (b) the claim OPT = sum 2 k_x iff satisfiable
    forms = []
    lits = lambda vs, bits: [(x, bool(b)) for x, b in zip(vs, bits)]
    # all 8 clauses on 3 variables: unsatisfiable
    forms.append((3, [lits((0, 1, 2), b) for b in itertools.product((0, 1), repeat=3)]))
    # 4 variables: for each value (a, b) of (x0, x1) the two clauses that forbid it, branching on x2 or x3
    for choice in itertools.product((2, 3), repeat=4):
        cl = []
        for (ab, z) in zip(itertools.product((0, 1), repeat=2), choice):
            for c in (0, 1):
                cl.append(lits((0, 1, z), (ab[0], ab[1], c)))
        forms.append((4, cl))
    # the same with one clause removed or one literal flipped (mostly satisfiable, near the threshold)
    for (nvar, cl) in list(forms[:9]):
        d = [list(c) for c in cl]; d.pop(random.randrange(len(d))); forms.append((nvar, d))
        d = [list(c) for c in cl]; i = random.randrange(len(d)); j = random.randrange(3)
        d[i][j] = (d[i][j][0], not d[i][j][1])
        if len(set(tuple(sorted(c)) for c in d)) == len(d):
            forms.append((nvar, d))
    # random formulas
    while len(forms) < 75:
        nvar = random.randint(3, 4)
        mcl = random.randint(4, 8)
        cl = set()
        while len(cl) < mcl:
            vs = sorted(random.sample(range(nvar), 3))
            cl.add(tuple((x, random.random() < 0.5) for x in vs))
        forms.append((nvar, [list(c) for c in cl]))
    nsat = nunsat = 0; ntight = 0; maxcells = 0; gaps = {}
    for idx, (nvar, cl) in enumerate(forms):
        target = 2 * 3 * len(cl)  # sum_x 2 k_x = 2 * (number of occurrences)
        opt = opt_r136(nvar, cl)
        sat = satisfiable(nvar, cl)
        assert opt <= target
        assert (opt == target) == sat, (cl, opt, target, sat)
        nsat += sat; nunsat += (not sat)
        if not sat:
            gaps[target - opt] = gaps.get(target - opt, 0) + 1
        if idx % 5 == 0:
            nv, cycles, attach, cv = build_r136(nvar, cl)
            edges = colour_r136(nv, cycles, attach, cv)
            Z = support_of_graph(nv, edges)
            assert len(set(Z)) == nv and T1(Z)
            dims = tuple(max(c[f] for c in Z) + 1 for f in range(3))
            assert all(sum(1 for c in Z if c[f] == v) <= 2 for f in range(3) for v in range(dims[f]))
            assert is_tight(Z)
            ntight += 1; maxcells = max(maxcells, nv)
    print(f"  {len(forms)} formulas (3 or 4 variables, up to 8 clauses): satisfiable {nsat}, unsatisfiable {nunsat}; "
          f"OPT <= sum 2 k_x always; OPT = sum 2 k_x iff satisfiable: all")
    print(f"  deficit sum 2 k_x - OPT on the unsatisfiable ones: {sorted(gaps.items())}")
    print(f"  colouring found, support of degree <= 2, (T1), tight (rank test over Q) on {ntight} of the instances "
          f"(largest: {maxcells} cells)")


if __name__ == "__main__":
    test_lemma_A()
    test_lemma_B()
    test_F055()
    test_reformulation()
    test_r136()
    print("ALL TESTS PASSED")
