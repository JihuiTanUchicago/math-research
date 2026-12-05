#!/usr/bin/env python3
"""Second AI audit (run 38): proofs/ACYCLIC_REDUCTION_CLAUDE.md (R218),
proofs/CLAUSE_GADGET_CLAUDE.md (R200, gadget and Step 1), proofs/COVER_RIGIDITY_CLAUDE.md (R198).
Standard library only; imports helpers of audit_nu_ind.py (run 33).
Modes:
  rule SEED N   R218: random 3-CNF, colouring by rule (C2) exactly as written (random greedy
                choices); checks proper colouring, attachment rule, a colour-1 edge in every
                segment, degree two, linear, Lemma A2 labels (zero sums, injective), generic
                tightness, (b,c)-forest, and nu_ind = t iff satisfiable from the definition.
  all SEED N    R218: for random small formulas enumerate ALL admissible colourings of every
                cycle; count (b,c)-cyclic supports with and without the segment requirement.
  gadget        R200: rebuild the 13-cell gadget from experiments/s22/r644_sat.py (pure-python
                functions only), compare with the listing, nu_ind by brute force, slice cover.
  r198 P Q      R198: exhaustive over F_P, all triples (|I_1|,|I_2|,|I_3|) with sum Q, all sets
                of pairwise non-proportional nonzero leg vectors: whenever <Q> lies in the
                span of the slice terms, the conclusion of R198 must hold.
"""
import sys, random, itertools, time, os, re
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import audit_nu_ind as N

def segments(L, ps):
    ps = sorted(ps); out = []
    for i, p in enumerate(ps):
        q = ps[(i + 1) % len(ps)]
        d = (q - p) % L or L
        out.append([(p + j) % L for j in range(d)])      # edges e_p .. e_{q-1}
    return out

def colour_rule(L, req, rng):
    """req: position -> prescribed colour (0,1,2; colour 0 is the paper's colour 1)."""
    col = [None] * L
    for p, r in req.items():
        o = [c for c in range(3) if c != r]; rng.shuffle(o)
        col[(p - 1) % L], col[p] = o
    for seg in segments(L, req):
        d = len(seg); assert d in (3, 4, 5)
        a, b = col[seg[0]], col[seg[-1]]
        inner = seg[1:-1]
        if 0 not in (a, b):
            col[inner[0]] = 0                              # first interior edge gets colour 1
            start = 1
        else:
            start = 0
        for j in range(start, len(inner)):
            forb = {col[seg[j]]}                           # predecessor (seg[j] precedes inner[j])
            if j == len(inner) - 1: forb.add(b)
            col[inner[j]] = rng.choice([c for c in range(3) if c not in forb])
    return col

def all_colourings(L, req, need_one):
    segs = segments(L, req); res = []
    for col in itertools.product(range(3), repeat=L):
        if any(col[i] == col[(i + 1) % L] for i in range(L)): continue
        if any(col[(p - 1) % L] == r or col[p] == r for p, r in req.items()): continue
        if need_one and any(all(col[e] != 0 for e in seg) for seg in segs): continue
        res.append(col)
    return res

def build_with(phi, colourer):
    """same output as N.build, colouring of each cycle given by colourer(x, L, req)."""
    occ = {}
    for ci, cl in enumerate(phi):
        assert len({abs(l) for l in cl}) == 3
        for i, l in enumerate(cl): occ.setdefault(abs(l), []).append((ci, i, l > 0))
    cells = []; idx = {}
    def cell(name):
        idx[name] = len(cells); cells.append(name); return idx[name]
    edges = {}; attach_col = {}; cyc = {}; reqs = {}
    for x, oc in occ.items():
        L = 4 * len(oc); vs = [cell(('v', x, i)) for i in range(L)]; cyc[x] = vs; reqs[x] = {}
        for j, (ci, i, pos) in enumerate(oc):
            p = 4 * j + (1 if pos else 0); attach_col[vs[p]] = (i, ci); reqs[x][p] = i
    for ci in range(len(phi)): cell(('c', ci))
    for v, (i, ci) in attach_col.items(): edges[frozenset((v, idx[('c', ci)]))] = i
    for x, vs in cyc.items():
        L = len(vs); col = colourer(x, L, reqs[x])
        for i in range(L):
            assert col[i] != col[(i + 1) % L], "improper"
            edges[frozenset((vs[i], vs[(i + 1) % L]))] = col[i]
        for p, r in reqs[x].items(): assert col[(p - 1) % L] != r and col[p] != r, "attachment rule"
    n = len(cells); coords = [[None] * 3 for _ in range(n)]
    for e, c in edges.items():
        for v in e:
            assert coords[v][c] is None, "colouring not proper"
            coords[v][c] = ('e',) + tuple(sorted(e))
    for v in range(n):
        for f in range(3):
            if coords[v][f] is None: coords[v][f] = ('p', v)
    Z = [tuple(c) for c in coords]
    return Z, cells, idx, edges, cyc, attach_col, occ, sum(2 * len(oc) for oc in occ.values()), reqs

def bc_forest(Z):
    par = {}
    def f(x):
        while par.setdefault(x, x) != x: x = par[x]
        return x
    for z in Z:
        a, b = f((1, z[1])), f((2, z[2]))
        if a == b: return False
        par[a] = b
    return True

def rand_phi(rng, nv, nc):
    return [tuple(v * rng.choice((1, -1)) for v in rng.sample(range(1, nv + 1), 3)) for _ in range(nc)]

def mode_rule(seed, num):
    rng = random.Random(seed); st = {}; t0 = time.time()
    for it in range(num):
        nv = rng.randint(3, 6); nc = rng.randint(1, 4) if it % 4 else rng.randint(5, 9)
        phi = rand_phi(rng, nv, nc)
        Z, cells, idx, edges, cyc, attach_col, occ, t, reqs = build_with(phi, lambda x, L, req: colour_rule(L, req, rng))
        for x, vs in cyc.items():                                   # colour-1 edge in every segment
            L = len(vs)
            for seg in segments(L, reqs[x]):
                assert any(edges[frozenset((vs[e], vs[(e + 1) % L]))] == 0 for e in seg)
        nb = N.check_support(Z)                                      # degree two, linear
        N.labels_lemma2(phi, Z, idx, cyc, attach_col, rng)           # Lemma A2 labels
        assert N.tight_generic(Z, rng)
        assert bc_forest(Z), "CYCLE in the (b,c)-graph"
        # deleting a first-coordinate group keeps the class (trivial, checked on one group)
        g = rng.choice(Z)[0]; assert bc_forest([z for z in Z if z[0] != g])
        st['instances'] = st.get('instances', 0) + 1
        a = N.sat(phi)
        if len(Z) <= 40:
            order = [idx[('c', ci)] for ci in range(len(phi))] + [v for xv in cyc for v in cyc[xv]]
            dl = time.time() + 120
            over, _ = N.nu_ind_at_least(Z, nb, order, t + 1, dl); assert not over
            eq, S = N.nu_ind_at_least(Z, nb, order, t, dl); assert eq == (a is not None)
            k = 'nu_ind exact, ' + ('satisfiable' if a else 'unsatisfiable'); st[k] = st.get(k, 0) + 1
    print('rule: seed', seed, st, 'time', round(time.time() - t0, 1), 's; all assertions passed')

def mode_all(seed, num):
    rng = random.Random(seed); tot = {True: [0, 0], False: [0, 0]}; t0 = time.time(); inst = 0
    for it in range(num):
        nv = rng.randint(3, 4); nc = rng.randint(1, 2)
        phi = rand_phi(rng, nv, nc)
        occ = {}
        for ci, cl in enumerate(phi):
            for i, l in enumerate(cl): occ.setdefault(abs(l), []).append((i, l > 0))
        for need in (True, False):
            lists = {}
            for x, oc in occ.items():
                req = {4 * j + (1 if pos else 0): i for j, (i, pos) in enumerate(oc)}
                lists[x] = all_colourings(4 * len(oc), req, need)
                assert lists[x]
            xs = list(lists)
            for combo in itertools.product(*[lists[x] for x in xs]):
                ch = dict(zip(xs, combo))
                Z = build_with(phi, lambda x, L, req: ch[x])[0]
                N.check_support(Z)
                tot[need][0] += 1; tot[need][1] += (not bc_forest(Z))
        inst += 1
    print('all: seed', seed, 'formulas', inst, '| with a colour-1 edge in every segment: colourings', tot[True][0],
          'cyclic', tot[True][1], '| all admissible colourings:', tot[False][0], 'cyclic', tot[False][1],
          '| time', round(time.time() - t0, 1), 's')
    assert tot[True][1] == 0

def mode_gadget():
    root = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
    src = open(os.path.join(root, 'experiments', 's22', 'r644_sat.py')).read()
    body = src.split('def colour_cycle')[1].split('def opt')[0]
    sup = 'def support' + src.split('def support')[1].split('if __name__')[0]
    ns = {}; exec('def colour_cycle' + body + sup, ns)
    V, E = ns['build'](3, [(1, 2, 3)]); cells = ns['support'](V, E)
    name = lambda v: ('e%d' % v[1]) if v[0] == 'e' else ('p%d' % v[1])
    got = [tuple(name(v) for v in c) for c in cells]
    listed = [('p0','e0','e3'),('e12','e0','e1'),('e2','p2','e1'),('e2','p3','e3'),
              ('e4','e7','p4'),('e4','e13','e5'),('e6','p6','e5'),('e6','e7','p7'),
              ('e8','e11','p8'),('e8','e9','e14'),('e10','e9','p10'),('e10','e11','p11'),('e12','e13','e14')]
    print('gadget cells from r644_sat.py:', got)
    assert got == listed, 'listing differs'
    Z = listed; n = len(Z); best = 0
    for mask in range(1 << n):
        S = [i for i in range(n) if mask >> i & 1]
        if len(S) > best and N.induced_def(Z, S): best = len(S)
    print('listing agrees; nu_ind (brute force over 2^13 subsets, definition) =', best); assert best == 6
    # minimum slice cover by brute force over sets of slices
    slices = sorted({(f, z[f]) for z in Z for f in range(3)})
    cover = None
    for k in range(1, 8):
        for comb in itertools.combinations(slices, k):
            if all(any(z[f] == v for f, v in comb) for z in Z): cover = k; break
        if cover: break
    print('minimum slice cover =', cover); assert cover == 7
    parts = [(0,'e2'),(1,'e0'),(0,'e4'),(0,'e6'),(0,'e8'),(0,'e10'),(0,'e12')]
    assert all(any(z[f] == v for f, v in parts) for z in Z)
    leg1 = [z for z in Z if z[0] in ('e2','e4','e6','e8','e10') or z == Z[12]]
    assert len(leg1) == 11 and Z[1] not in leg1
    X = [z for z in leg1 if z[0] not in ('e2', 'e8', 'e10')]
    print('X =', X); assert X == [Z[4], Z[5], Z[6], Z[7], Z[12]]

def rank_span(vecs, p):
    """row-reduce list of vectors (lists mod p); return pivot dict."""
    piv = {}
    for v in vecs:
        v = v[:]
        for c, w in piv.items():
            if v[c]:
                f = v[c]; v = [(a - f * b) % p for a, b in zip(v, w)]
        nz = next((i for i, a in enumerate(v) if a), None)
        if nz is None: continue
        inv = pow(v[nz], p - 2, p); v = [a * inv % p for a in v]
        for c in list(piv):
            if piv[c][nz]:
                f = piv[c][nz]; piv[c] = [(a - f * b) % p for a, b in zip(piv[c], v)]
        piv[nz] = v
    return piv

def in_span(piv, v, p):
    v = v[:]
    for c, w in piv.items():
        if v[c]:
            f = v[c]; v = [(a - f * b) % p for a, b in zip(v, w)]
    return not any(v)

def mode_r198(p, q):
    t0 = time.time()
    pts = []
    for v in itertools.product(range(p), repeat=q):
        nz = next((a for a in v if a), None)
        if nz == 1: pts.append(v)
    unit = [[1 if (i == j == k) else 0 for i in range(q) for j in range(q) for k in range(q)]]
    # span of alpha (x) (anything) in leg l, as q^2 generators; precompute reduced bases per (leg, point)
    def gens(leg, a):
        out = []
        for j in range(q):
            for k in range(q):
                v = [0] * q ** 3
                for i in range(q):
                    if a[i]:
                        ix = (i, j, k) if leg == 0 else ((j, i, k) if leg == 1 else (j, k, i))
                        v[ix[0] * q * q + ix[1] * q + ix[2]] = a[i]
                out.append(v)
        return out
    G = {(leg, a): gens(leg, a) for leg in range(3) for a in pts}
    tested = dec = 0
    def coord_basis(vs):
        """do vs form a basis of a coordinate subspace? return its index set or None"""
        J = sorted({i for v in vs for i in range(q) if v[i]})
        if len(J) != len(vs): return None
        piv = rank_span([list(v) for v in vs], p)
        return J if len(piv) == len(vs) else None
    for n1 in range(q + 1):
        for n2 in range(q + 1 - n1):
            n3 = q - n1 - n2
            for A in itertools.combinations(pts, n1):
                for B in itertools.combinations(pts, n2):
                    for C in itertools.combinations(pts, n3):
                        tested += 1
                        # quick necessary filter is NOT applied: full membership test
                        vecs = [g for a in A for g in G[(0, a)]] + [g for b in B for g in G[(1, b)]] + [g for c in C for g in G[(2, c)]]
                        piv = rank_span(vecs, p)
                        if in_span(piv, unit[0], p):
                            dec += 1
                            J1, J2, J3 = coord_basis(A), coord_basis(B), coord_basis(C)
                            assert J1 is not None and J2 is not None and J3 is not None, ('R198 FAILS', A, B, C)
                            assert sorted(J1 + J2 + J3) == list(range(q)), ('partition FAILS', A, B, C)
    print('r198: p =', p, 'q =', q, 'configurations of leg vectors', tested, 'with <q> in the span', dec,
          '; conclusion of R198 holds in all; time', round(time.time() - t0, 1), 's')

if __name__ == '__main__':
    m = sys.argv[1]
    if m == 'rule': mode_rule(int(sys.argv[2]), int(sys.argv[3]))
    elif m == 'all': mode_all(int(sys.argv[2]), int(sys.argv[3]))
    elif m == 'gadget': mode_gadget()
    elif m == 'r198': mode_r198(int(sys.argv[2]), int(sys.argv[3]))
