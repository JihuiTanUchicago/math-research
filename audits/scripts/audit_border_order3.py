#!/usr/bin/env python3
"""Second AI audit (run 35) of proofs/BORDER_SUBRANK_ORDER3_CLAUDE.md (F123, F124) and
proofs/ORDER3_CONDITIONAL_CLAUDE.md (R201).  Standard library only.
  A  triangle graph tensor = W after relabelling; Q(W) = 1 over F_2, F_3 (all restrictions);
     Cayley hyperdeterminant: 0 on random images of W, 1 on <2>.
  B  supp <2,2,2>: degree two, tight (explicit zero-sum labels, injective per coordinate), nu_ind = 2 (all subsets).
  C  graph tensors T_G (random 3-coloured graphs): nu_ind(supp) = nu(G), min slice cover = VC(G).
  D  private-index order-3 supports (bipartite multigraph): nu_ind = nu = min slice cover.
  E  R136 family (builder of audit_nu_ind.py): 8-clause instance has 104 cells, t = 48, an induced
     matching of size 47; slice cover of size t + m exhibited; one-clause gadget 13 cells, t = 6.
  F  slice deletion Q(T) <= Q(T - S) + 1: the linear-algebra step, tested over F_2, F_3.
Usage: python3 audit_border_order3.py
"""
import itertools, random, sys, time, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import audit_nu_ind as N
rng = random.Random(35)
t0 = time.time()

def induced(Z, S):
    k = len(Z[0])
    for f in range(k):
        if len({Z[v][f] for v in S}) != len(S): return False
    box = [{Z[v][f] for v in S} for f in range(k)]
    Ss = set(S)
    return not any(v not in Ss and all(Z[v][f] in box[f] for f in range(k)) for v in range(len(Z)))

def nu_ind(Z):
    n = len(Z)
    for s in range(n, 0, -1):
        for S in itertools.combinations(range(n), s):
            if induced(Z, S): return s
    return 0

def min_cover(Z):
    vals = sorted({(f, z[f]) for z in Z for f in range(len(z))}, key=repr)
    # only values in >= 2 cells matter, plus count of cells left (each needs one slice)
    for s in range(0, len(Z) + 1):
        for C in itertools.combinations(vals, s):
            Cs = set(C)
            if all(any((f, z[f]) in Cs for f in range(len(z))) for z in Z): return s

# ---------- A
tri = [('a', 'b', 'p1'), ('p2', 'b', 'c'), ('a', 'p3', 'c')]
rel = [{'a': 0, 'p2': 1}, {'b': 0, 'p3': 1}, {'c': 0, 'p1': 1}]
Wc = sorted(tuple(rel[f][z[f]] for f in range(3)) for z in tri)
assert Wc == [(0, 0, 1), (0, 1, 0), (1, 0, 0)]
def act(T, A, B, C, p):
    R = {}
    for i, j, k in itertools.product(range(2), repeat=3):
        s = 0
        for (a, b, c), v in T.items(): s += A[i][a] * B[j][b] * C[k][c] * v
        R[(i, j, k)] = s % p if p else s
    return R
def subrank2(T, p):
    """is there (A,B,C) in M_2(F_p)^3 with (A,B,C)T = <2>?  For each A, B: need E_00, E_11 in the
    span of the two leg-3 slices of (A,B,I)T with coefficient vectors c_0, c_1 (rows of C)."""
    I = ((1, 0), (0, 1))
    mats = [((a, b), (c, d)) for a, b, c, d in itertools.product(range(p), repeat=4)]
    for A in mats:
        for B in mats:
            R = act(T, A, B, I, p)
            ok = [False, False]
            for c0, c1 in itertools.product(range(p), repeat=2):
                M = tuple((c0 * R[(i, j, 0)] + c1 * R[(i, j, 1)]) % p for i in range(2) for j in range(2))
                if M == (1, 0, 0, 0): ok[0] = True
                if M == (0, 0, 0, 1): ok[1] = True
            if ok[0] and ok[1]: return True
    return False
W = {c: 1 for c in Wc}; U2 = {(0, 0, 0): 1, (1, 1, 1): 1}
for p in (2, 3):
    assert subrank2(U2, p) and not subrank2(W, p)
def hdet(T):
    a = lambda i, j, k: T.get((i, j, k), 0)
    return (a(0,0,0)**2*a(1,1,1)**2 + a(0,0,1)**2*a(1,1,0)**2 + a(0,1,0)**2*a(1,0,1)**2 + a(1,0,0)**2*a(0,1,1)**2
        - 2*(a(0,0,0)*a(0,0,1)*a(1,1,0)*a(1,1,1) + a(0,0,0)*a(0,1,0)*a(1,0,1)*a(1,1,1) + a(0,0,0)*a(1,0,0)*a(0,1,1)*a(1,1,1)
             + a(0,0,1)*a(0,1,0)*a(1,0,1)*a(1,1,0) + a(0,0,1)*a(1,0,0)*a(0,1,1)*a(1,1,0) + a(0,1,0)*a(1,0,0)*a(0,1,1)*a(1,0,1))
        + 4*(a(0,0,0)*a(0,1,1)*a(1,0,1)*a(1,1,0) + a(0,0,1)*a(0,1,0)*a(1,0,0)*a(1,1,1)))
assert hdet(U2) == 1 and hdet(W) == 0
rm = lambda: tuple(tuple(rng.randint(-9, 9) for _ in range(2)) for _ in range(2))
det2 = lambda M: M[0][0] * M[1][1] - M[0][1] * M[1][0]
for _ in range(300):
    A, B, C = rm(), rm(), rm()
    assert hdet(act(W, A, B, C, 0)) == 0
    assert hdet(act(U2, A, B, C, 0)) == (det2(A) * det2(B) * det2(C)) ** 2
print("A  triangle = W; Q(W) = 1 and Q(<2>) = 2 over F_2, F_3 (all A, B, C); Det = 0 on 300 images of W, "
      "Det((A,B,C)<2>) = (detA detB detC)^2: pass  %.1fs" % (time.time() - t0))

# ---------- B
MM = [((i, j), (j, k), (k, i)) for i, j, k in itertools.product(range(2), repeat=3)]
for f in range(3):
    cnt = {}
    for z in MM: cnt[z[f]] = cnt.get(z[f], 0) + 1
    assert set(cnt.values()) == {2}
# explicit integer labels: u1(ij) = x_i - y_j, u2(jk) = y_j - w_k, u3(ki) = w_k - x_i
x, y, w = (0, 1), (10, 30), (100, 500)
lab = [{(i, j): x[i] - y[j] for i in range(2) for j in range(2)}, {(j, k): y[j] - w[k] for j in range(2) for k in range(2)},
       {(k, i): w[k] - x[i] for i in range(2) for k in range(2)}]
assert all(sum(lab[f][z[f]] for f in range(3)) == 0 for z in MM) and all(len(set(l.values())) == 4 for l in lab)
assert nu_ind(MM) == 2
print("B  supp <2,2,2>: 8 cells, degree two, tight (explicit labels), nu_ind = 2: pass")

# ---------- C
def matching_number(edges):
    best = 0
    for s in range(len(edges), 0, -1):
        for S in itertools.combinations(edges, s):
            vs = [v for e in S for v in e]
            if len(set(vs)) == len(vs): return s
    return 0
def vc(edges):
    vs = sorted({v for e in edges for v in e})
    for s in range(len(vs) + 1):
        for C in itertools.combinations(vs, s):
            if all(u in C or v in C for u, v in edges): return s
nG = 0; gap = 0
graphs = [("triangle", [0, 1, 2], [(0, 1), (1, 2), (0, 2)])]
for _ in range(150):
    nv = rng.randint(3, 7); col = [rng.randrange(3) for _ in range(nv)]
    E = [(u, v) for u in range(nv) for v in range(u + 1, nv) if col[u] != col[v] and rng.random() < 0.5]
    if 1 <= len(E) <= 9: graphs.append(("rnd", col, E))
for name, col, E in graphs:
    Z = []
    for ei, (u, v) in enumerate(E):
        z = [None] * 3; z[col[u]] = ('v', u); z[col[v]] = ('v', v)
        z[3 - col[u] - col[v]] = ('p', ei); Z.append(tuple(z))
    nu, tau = matching_number(E), vc(E)
    assert nu_ind(Z) == nu and min_cover(Z) == tau
    nG += 1; gap += (tau > nu)
print("C  %d graph tensors (triangle + random 3-coloured, <= 9 edges): nu_ind(supp T_G) = nu(G) and "
      "min slice cover = VC(G); VC > nu on %d of them: pass  %.1fs" % (nG, gap, time.time() - t0))

# ---------- D
nD = 0
for _ in range(150):
    a, b = rng.randint(1, 4), rng.randint(1, 4)
    E = [(rng.randrange(a), rng.randrange(b)) for _ in range(rng.randint(1, 8))]   # parallel edges allowed
    Z = [(('l', u), ('r', v), ('w', i)) for i, (u, v) in enumerate(E)]
    simple = sorted(set((('l', u), ('r', v)) for u, v in E))
    nu = matching_number(simple)
    assert nu_ind(Z) == nu == min_cover(Z)
    nD += 1
print("D  %d private-index supports (bipartite multigraphs): nu_ind = nu = min slice cover: pass  %.1fs" % (nD, time.time() - t0))

# ---------- E
def cover_t_plus_m(phi, Z, idx, cyc, t):
    C = set()
    for xv, vs in cyc.items():
        L = len(vs)
        for i in range(0, L, 2):
            a, b = vs[i], vs[(i + 1) % L]
            sh = [(f, Z[a][f]) for f in range(3) if Z[a][f] == Z[b][f]]
            assert len(sh) == 1; C.add(sh[0])
    assert len(C) == t // 1 // 1 and len(C) == sum(len(vs) // 2 for vs in cyc.values()) == t
    for ci in range(len(phi)):
        C.add((0, Z[idx[('c', ci)]][0]))
    assert len(C) == t + len(phi)
    assert all(any((f, z[f]) in C for f in range(3)) for z in Z)
unsat = [tuple(s * v for s, v in zip(sg, (1, 2, 3))) for sg in itertools.product((1, -1), repeat=3)]
assert N.sat(unsat) is None and all(N.sat(unsat[:d] + unsat[d + 1:]) is not None for d in range(8))
Z, cells, idx, edges, cyc, attach_col, occ, t = N.build(unsat, rng)
nb = N.check_support(Z)
assert (len(Z), t) == (104, 48)
cover_t_plus_m(unsat, Z, idx, cyc, t)
order = [idx[('c', ci)] for ci in range(8)] + [v for xv in cyc for v in cyc[xv]]
ok, S = N.nu_ind_at_least(Z, nb, order, 47, time.time() + 300)
assert ok and len(S) >= 47 and induced(Z, S)
print("E  8-clause unsatisfiable formula: 104 cells, t = 48, induced matching of size %d found (definition re-checked), "
      "slice cover of size t + m = 56  %.1fs" % (len(S), time.time() - t0))
one = [(1, 2, 3)]
Z1, _, idx1, _, cyc1, _, _, t1 = N.build(one, rng)
assert (len(Z1), t1) == (13, 6) and nu_ind(Z1) == 6
cover_t_plus_m(one, Z1, idx1, cyc1, t1)
for _ in range(100):
    nvar = rng.randint(3, 9); m = rng.randint(1, 20)
    phi = [tuple(v * rng.choice((1, -1)) for v in rng.sample(range(1, nvar + 1), 3)) for _ in range(m)]
    Zp, _, idxp, _, cycp, _, _, tp = N.build(phi, rng)
    cover_t_plus_m(phi, Zp, idxp, cycp, tp)
print("E  one-clause gadget: 13 cells, t = 6 = nu_ind; slice cover of size t + m on 100 random formulas: pass  %.1fs" % (time.time() - t0))

# ---------- F  <q> minus a tensor a (x) M (one slice after restriction) still restricts to <q-1>:
# P = projection killing a; (P,I,I)<q> = sum_{i != j} P e_i (x) (e_i e_i + c_i e_j e_j), then kill e_j in legs 2, 3.
for p in (2, 3):
    for q in (2, 3, 4):
        for a in itertools.product(range(p), repeat=q):
            if not any(a): continue
            j = next(i for i in range(q) if a[i]); inv = pow(a[j], p - 2, p)
            # leg-1 map: e_i -> e_i - (a_i / a_j) e_j ... we need a map killing a: L(v) = v - (v_j / a_j) a
            def L(v): return tuple((v[i] - v[j] * inv * a[i]) % p for i in range(q))
            assert not any(L(a))
            T = {}
            for i in range(q):
                Le = L(tuple(int(k == i) for k in range(q)))
                for k in range(q):
                    if Le[k] and i != j:            # legs 2, 3: kill e_j
                        T[(k, i, i)] = (T.get((k, i, i), 0) + Le[k]) % p
            # T should be sum_{i != j} e_i (x) e_i (x) e_i  (since L e_i = e_i for i != j)
            assert {c: v for c, v in T.items() if v} == {(i, i, i): 1 for i in range(q) if i != j}
print("F  slice deletion step: (L,pi,pi)(<q> - a (x) M) = <q-1> for all nonzero a, q <= 4, F_2, F_3: pass")
print("ALL PASS  %.1fs" % (time.time() - t0))
