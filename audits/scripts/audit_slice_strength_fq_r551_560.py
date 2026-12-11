"""Second AI audit, run 163: proofs/SLICE_STRENGTH_FQ_CLAUDE.md lines 337 to 402 (rounds 551 to 560: R099 to R102).
Standard library only.  python3 audit_slice_strength_fq_r551_560.py
T5  R100 / R101 reduction on random d-coloured graphs (d = 3, 4, 5): constant-sum labels (all d coordinates) injective
    and antichain; sc(Z) = VC(G) by brute force; for d >= 4 the (x1,x2,x3)-projection is injective and an antichain
    for the three-coordinate labelling of R101 (b).
T6  R099 over F_2 itself (auditor note N5): a multilinear form in d groups vanishing as a function on a subspace W
    vanishes on A_1 x ... x A_d, A_j = {w_j : w in W, w_1 = ... = w_{j-1} = 0}.
"""
import itertools, random
rng = random.Random(1630)

def instance(d, nv, pe):
    col = [rng.randrange(d) for _ in range(nv)]
    E = [(u, v) for u in range(nv) for v in range(u + 1, nv) if col[u] != col[v] and rng.random() < pe]
    part = dict(enumerate(col)); node = nv; H = []
    for (u, v) in E:
        e = [None] * d; e[col[u]] = u; e[col[v]] = v
        for p in range(d):
            if e[p] is None: e[p] = node; part[node] = p; node += 1
        H.append(tuple(e))
    return col, E, H, node, part
def labels(H, N, nv, coords):
    """constant-sum labels on the coordinates in 'coords': graph vertices and all but one private vertex get fresh
    powers, the closing private vertex (first private coordinate in coords) gets K minus the rest"""
    K = 4 ** (N + 5); lab = {}; cnt = [0]
    def fresh():
        cnt[0] += 1; return 4 ** cnt[0]
    for v in range(nv): lab[v] = fresh()
    for e in H:
        priv = [e[p] for p in coords if e[p] >= nv]
        assert priv
        for x in priv[1:]: lab[x] = fresh()
        lab[priv[0]] = K - sum(lab[e[p]] for p in coords if e[p] != priv[0])
    return lab, K
def antichain(vecs):
    return not any(all(a <= b for a, b in zip(x, y)) or all(b <= a for a, b in zip(x, y)) for x, y in itertools.combinations(vecs, 2))
def vc(nv, E):
    for k in range(nv + 1):
        for c in itertools.combinations(range(nv), k):
            s = set(c)
            if all(u in s or v in s for u, v in E): return k
def sc(H, d):
    sl = {}
    for i, e in enumerate(H):
        for p in range(d): sl.setdefault((p, e[p]), set()).add(i)
    # slices through private vertices are dominated; brute force over all slices that cover >= 1 edge, pruned by size
    S = [frozenset(x) for x in sl.values()]
    S = [x for x in S if not any(x < y for y in S)]; S = list(set(S))
    for k in range(len(H) + 1):
        for c in itertools.combinations(S, k):
            if len(set().union(*c)) == len(H) if c else not H: return k
def t5():
    n = 0
    for trial in range(120):
        d = rng.choice((3, 4, 5)); nv = rng.randint(4, 8)
        col, E, H, N, part = instance(d, nv, 0.5)
        if not E: continue
        lab, K = labels(H, N, nv, range(d))
        vec = [tuple(lab[x] for x in e) for e in H]
        assert all(sum(v) == K for v in vec)
        for p in range(d):
            xs = [x for x in range(N) if part[x] == p and x in lab]
            assert len({lab[x] for x in xs}) == len(xs)
        assert antichain(vec)
        assert sc(H, d) == vc(nv, E)
        if d >= 4:
            lab3, K3 = labels(H, N, nv, range(3))
            v3 = [tuple(lab3[x] for x in e[:3]) for e in H]
            assert len(set(v3)) == len(v3) and all(sum(v) == K3 for v in v3) and antichain(v3)
            for p in range(3):
                xs = {e[p] for e in H}
                assert len({lab3[x] for x in xs}) == len(xs)
        n += 1
    print("T5  R100 / R101 reduction: %d random coloured graphs (d = 3, 4, 5): labels, antichain, sc = VC, 3-projection: all ok" % n)
def t6(d=4, m=2, trials=300):
    nvar = d * m; cells = list(itertools.product(range(m), repeat=d)); tested = fails = 0
    grp = lambda w, j: (w >> (j * m)) & ((1 << m) - 1)
    for _ in range(trials):
        gens = [rng.getrandbits(nvar) for _ in range(rng.randint(2, nvar - 1))]
        W = {0}
        for g in gens: W |= {w ^ g for w in W}
        rows = []
        for w in W:
            r = 0
            for i, c in enumerate(cells):
                if all((grp(w, j) >> c[j]) & 1 for j in range(d)): r |= 1 << i
            rows.append(r)
        piv = {}
        for r in rows:
            while r:
                h = r.bit_length() - 1
                if h in piv: r ^= piv[h]
                else: piv[h] = r; break
        for h in sorted(piv):
            for h2 in piv:
                if h2 != h and (piv[h2] >> h) & 1: piv[h2] ^= piv[h]
        basis = []
        for f in range(len(cells)):
            if f in piv: continue
            v = 1 << f
            for h in piv:
                if (piv[h] >> f) & 1: v |= 1 << h
            basis.append(v)
        A = [sorted({grp(w, j) for w in W if all(grp(w, i) == 0 for i in range(j))}) for j in range(d)]
        prod = 1
        for a in A: prod *= len(a)
        assert prod == len(W)
        for F in basis:
            tested += 1
            for a in itertools.product(*A):
                val = 0
                for i, c in enumerate(cells):
                    if (F >> i) & 1 and all((a[j] >> c[j]) & 1 for j in range(d)): val ^= 1
                fails += val
    print("T6  R099 over F_2 (d = %d, groups of dimension %d): %d subspaces, %d forms vanishing on W tested, failures: %d" % (d, m, trials, tested, fails))
t5(); t6(); t6(d=5, m=2, trials=60)
