#!/usr/bin/env python3
"""Pass 2 (run 318) for proofs/SLICE_STRENGTH_FQ_CLAUDE.md, rounds 551 to 572.

TA  R100 (round 555): EXACT slice rank over F_2 of the graph tensors T_G (3-coloured G) equals VC(G).
    sr(T) = min over subspaces U1, U2 of codim U1 + codim U2 + dim span{T(u1,u2,.)}, all subspaces
    enumerated.  This does not use Sawin-Tao or the antichain labelling (pass 1 tested sc = VC only).
TB  R104 (round 568) and auditor note N6 (run 164): bounds on AR_q from a brute-force count of
    Z(F_q) taken from the definition (no stratum formula), q = 2, 3, 4, 5 for d = 3 and q = 3, 4, 5
    for d = 4.  Also Z(F_q) nonempty piece check: |Z| <= 2^N q^(N-VC).
Standard library only.
"""
import itertools, math, random, sys
random.seed(318)

def make(d, sizes, p):
    """random d-coloured graph; returns (edges, cells, dims).  cells: tuples of d indices."""
    verts = [(c, i) for c in range(d) for i in range(sizes[c])]
    edges = [(a, b) for a, b in itertools.combinations(verts, 2) if a[0] != b[0] and random.random() < p]
    dims = list(sizes)
    cells = []
    for a, b in edges:
        cell = []
        for g in range(d):
            if g == a[0]: cell.append(a[1])
            elif g == b[0]: cell.append(b[1])
            else:
                cell.append(dims[g]); dims[g] += 1
        cells.append(tuple(cell))
    return verts, edges, cells, dims

def vc(verts, edges):
    for k in range(len(verts) + 1):
        for C in itertools.combinations(verts, k):
            S = set(C)
            if all(a in S or b in S for a, b in edges): return k

# ---------- TA ----------
def subspaces(n):
    """all subspaces of F_2^n as (dim, basis list)"""
    out = {}
    def span(basis):
        s = {0}
        for b in basis: s |= {x ^ b for x in s}
        return frozenset(s)
    frontier = {frozenset([0]): []}
    out.update(frontier)
    while frontier:
        new = {}
        for s, basis in frontier.items():
            for v in range(1, 1 << n):
                if v not in s:
                    t = span(basis + [v])
                    if t not in out and t not in new: new[t] = basis + [v]
        out.update(new); frontier = new
    return [(len(b), b) for b in out.values()]

def rank2(vecs):
    piv = {}
    r = 0
    for v in vecs:
        while v:
            h = v.bit_length() - 1
            if h in piv: v ^= piv[h]
            else: piv[h] = v; r += 1; break
    return r

def slice_rank_f2(cells, dims):
    order = sorted(range(3), key=lambda g: dims[g])
    g1, g2, g3 = order
    n1, n2 = dims[g1], dims[g2]
    M = [[0] * n2 for _ in range(n1)]
    for c in cells: M[c[g1]][c[g2]] ^= 1 << c[g3]
    S1, S2 = subspaces(n1), subspaces(n2)
    # row vectors for u1 in basis: for each u1 list over j
    best = min(dims)
    for k1, B1 in S1:
        c1 = n1 - k1
        if c1 >= best: continue
        rows = []
        for u in B1:
            r = [0] * n2
            for i in range(n1):
                if u >> i & 1:
                    for j in range(n2): r[j] ^= M[i][j]
            rows.append(r)
        for k2, B2 in S2:
            c2 = n2 - k2
            if c1 + c2 >= best: continue
            vecs = []
            for r in rows:
                for u2 in B2:
                    x = 0
                    for j in range(n2):
                        if u2 >> j & 1: x ^= r[j]
                    vecs.append(x)
            v = c1 + c2 + rank2(vecs)
            if v < best: best = v
    return best

def TA():
    cnt = {}
    done = 0
    tries = 0
    while done < 60 and tries < 5000:
        tries += 1
        sizes = [random.randint(1, 3) for _ in range(3)]
        verts, edges, cells, dims = make(3, sizes, random.choice([0.3, 0.5, 0.7]))
        if not edges or sorted(dims)[1] > 5 or sorted(dims)[0] > 4: continue
        v = vc(verts, edges); s = slice_rank_f2(cells, dims)
        if v != s:
            print("TA MISMATCH", sizes, edges, v, s); sys.exit(1)
        cnt[v] = cnt.get(v, 0) + 1; done += 1
    # fixed instances: triangle, C5 (3-coloured), K_{2,2} plus a chord vertex
    tri = ([(0,0),(1,0),(2,0)], [((0,0),(1,0)),((0,0),(2,0)),((1,0),(2,0))])
    for name, sizes, E in [("triangle", [1,1,1], tri[1]),
                           ("C5", [2,2,1], [((0,0),(1,0)),((1,0),(0,1)),((0,1),(1,1)),((1,1),(2,0)),((2,0),(0,0))])]:
        dims = list(sizes); cells = []
        for a, b in E:
            cell = []
            for g in range(3):
                if g == a[0]: cell.append(a[1])
                elif g == b[0]: cell.append(b[1])
                else: cell.append(dims[g]); dims[g] += 1
            cells.append(tuple(cell))
        verts = [(c, i) for c in range(3) for i in range(sizes[c])]
        v = vc(verts, E); s = slice_rank_f2(cells, dims)
        print("TA  %-8s dims %s  VC = %d, exact sr over F_2 = %d" % (name, dims, v, s))
        assert v == s
    # control: a non-antichain tensor where the cover number exceeds sr: the 2x2x2 'all cells with a+b+c even' has
    # support of 4 cells, sc = 2 = sr; use instead the full 2x2x2 tensor of ones: sc = 2, sr = 1.
    full = [(a, b, c) for a in range(2) for b in range(2) for c in range(2)]
    assert slice_rank_f2(full, [2, 2, 2]) == 1
    print("TA  control: all-ones 2x2x2 tensor: slice cover 2, exact sr = 1 (the decision procedure sees cancellation)")
    print("TA  R100: exact sr_F2(T_G) = VC(G) on %d random 3-coloured graphs, VC distribution %s" % (done, sorted(cnt.items())))

# ---------- TB ----------
def field(q):
    if q in (2, 3, 5):
        return (lambda a, b: (a + b) % q), (lambda a, b: (a * b) % q)
    assert q == 4   # F_4 = {0,1,w,w+1} as 2-bit masks, w^2 = w + 1
    def mul(a, b):
        r = 0
        if b & 1: r ^= a
        if b & 2: r ^= (a << 1)
        if r & 4: r ^= 7
        return r
    return (lambda a, b: a ^ b), mul

def count_Z(d, cells, dims, q):
    add, mul = field(q)
    offs = [0]
    for g in range(d - 1): offs.append(offs[-1] + dims[g])
    N = offs[-1]
    byz = {}
    for c in cells:
        byz.setdefault(c[d - 1], []).append([offs[g] + c[g] for g in range(d - 1)])
    eqs = list(byz.values())
    cnt = 0
    for x in itertools.product(range(q), repeat=N):
        ok = True
        for terms in eqs:
            s = 0
            for t in terms:
                m = 1
                for i in t: m = mul(m, x[i])
                s = add(s, m)
            if s: ok = False; break
        if ok: cnt += 1
    return N, cnt

def TB():
    stats = {}
    worst_lo = worst_hi = None
    for d, qs in [(3, [2, 3, 4, 5]), (4, [3, 4, 5])]:
        done = 0; tries = 0
        while done < 40 and tries < 20000:
            tries += 1
            sizes = [random.randint(1, 2) for _ in range(d)]
            verts, edges, cells, dims = make(d, sizes, random.choice([0.25, 0.4, 0.6]))
            if not edges: continue
            N = sum(dims[:d - 1])
            if N > 9: continue
            v = vc(verts, edges)
            n12 = sum(sizes[:d - 1])
            used = False
            for q in qs:
                if q ** N > 70000: continue
                N2, z = count_Z(d, cells, dims, q)
                ar = N - math.log(z, q)
                lg = lambda t: math.log(t, q)
                assert z <= 2 ** N * q ** (N - v), ("piece bound", d, q, edges)
                if d == 3:
                    lo = v - n12 * lg(2); hi = v + n12 * lg(q / (q - 1))
                    assert lo - 1e-9 <= ar <= hi + 1e-9, ("R104", q, sizes, edges, lo, ar, hi)
                else:
                    lo = v - N * lg(2); hi = v + N * lg(q / (q - 1)) + v * lg(2)
                    assert lo - 1e-9 <= ar <= hi + 1e-9, ("N6", q, sizes, edges, lo, ar, hi)
                # R104-type bound also for d = 4 with vertex count only (NOT claimed anywhere): record violations
                key = (d, q); st = stats.setdefault(key, [0, 9.0, 9.0])
                st[0] += 1; st[1] = min(st[1], ar - lo); st[2] = min(st[2], hi - ar)
                used = True
            if used: done += 1
    for (d, q), (n, a, b) in sorted(stats.items()):
        print("TB  d = %d, q = %d: %3d instances, bounds hold; smallest slack below %.3f, above %.3f" % (d, q, n, a, b))
    print("TB  R104 (d = 3) and N6 (d = 4) bounds confirmed by brute-force counts of Z(F_q); |Z| <= 2^N q^(N-VC) in all")

TA(); TB()
