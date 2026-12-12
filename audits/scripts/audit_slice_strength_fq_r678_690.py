# Audit run 173: proofs/SLICE_STRENGTH_FQ_CLAUDE.md rounds 678 to 690 (index structure of round 680, row
# replacement of round 682, R146, R147, R148 and its strengthening, torus degeneration of rounds 689 / 690).
# Python 3 standard library only.  Usage: python3 -u audit_slice_strength_fq_r678_690.py [t1 t2 t3 t4 t5 ...]
import itertools, random, sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from audit_slice_strength_fq_r645_655 import Qge, rank_mod
from audit_slice_strength_fq_r656_665 import value_degree, nu_ind, compress, is_induced_matching
from audit_slice_strength_fq_r666_672 import is_linear, tight
T0 = time.time()
def stamp(s): print('  [%.0fs] %s' % (time.time() - T0, s)); sys.stdout.flush()

# ---------------------------------------------------------------- combinatorics (R146, R147)
def groups_of(cells):
    g = {}
    for x in cells: g.setdefault(x[0], []).append(x)
    return g
def partner(cells, y, f):
    l = [u for u in cells if u != y and u[f] == y[f]]
    return l[0] if l else None
def induced(cells, S):
    s = 0
    for i, x in enumerate(cells):
        if x in S: s |= 1 << i
    return is_induced_matching(cells, s)
def K_edges(cells):
    E = set()
    for u, v in itertools.combinations(cells, 2):
        if u[1] == v[1] or u[2] == v[2]: E.add(frozenset((u, v)))
    for y in cells:
        u, v = partner(cells, y, 1), partner(cells, y, 2)
        if u is not None and v is not None and u != v: E.add(frozenset((u, v)))
    return E
def selections(cells, avals=None):
    g = groups_of(cells)
    keys = sorted(g) if avals is None else sorted(avals)
    return itertools.product(*[g[a] for a in keys])
def has_pim_K(cells):
    E = K_edges(cells)
    return any(not any(frozenset(p) in E for p in itertools.combinations(S, 2)) for S in selections(cells))
def random_vd2(rng, dims, k, linear=True):
    # greedy: add random cells keeping value degree <= 2 (and linearity if asked); may return fewer than k cells
    Z = []
    for _ in range(60):
        x = tuple(rng.randrange(n) for n in dims)
        if x in Z or any(sum(1 for y in Z if y[f] == x[f]) >= 2 for f in range(3)): continue
        if linear and any(sum(x[f] == y[f] for f in range(3)) >= 2 for y in Z): continue
        Z.append(x)
        if len(Z) == k: break
    return compress(sorted(Z))[0]
def random_tight(rng, d, nb, k):
    As = rng.sample(range(0, 40), d); Bs = rng.sample(range(0, 40), nb)
    cells = set()
    while len(cells) < k: cells.add((rng.choice(As), rng.choice(Bs)))
    return sorted((a, b, -a - b) for a, b in cells)

def t1(N=3000):
    print('T1 R146: for EVERY selection S (one cell per a-group): induced matching <=> independent in K')
    rng = random.Random(11)
    for linear in (True, False):
        sup = sel = bad = nonlin = 0
        while sup < N:
            dims = (rng.randint(2, 5), rng.randint(2, 6), rng.randint(2, 6)); k = rng.randint(2, 10)
            if k > 2 * min(dims): continue
            if rng.random() < 0.5:
                Z = random_tight(rng, dims[0], dims[1], min(k, dims[0] * dims[1]))
                if value_degree(Z) > 2: continue
                Z = compress(Z)[0]
            else: Z = random_vd2(rng, dims, k, linear)
            if not linear and is_linear(Z): continue
            sup += 1; E = K_edges(Z)
            for S in selections(Z):
                sel += 1
                if induced(Z, set(S)) != (not any(frozenset(p) in E for p in itertools.combinations(S, 2))): bad += 1
        print('  %s supports: %d, selections: %d, disagreements: %d' % ('linear' if linear else 'NON-linear', sup, sel, bad))
    stamp('done')

def t2(N=5000):
    print('T2 R147: nu_ind >= d - k  <=>  some k a-values can be dropped leaving a perfect induced matching (K-test)')
    rng = random.Random(12); bad = 0; hist = {}
    for _ in range(N):
        while True:
            d = rng.randint(2, 5); Z = random_tight(rng, d, rng.randint(2, 6), rng.randint(d, 2 * d))
            if value_degree(Z) <= 2: break
        Z = compress(Z)[0]; avals = sorted(set(x[0] for x in Z)); d = len(avals)
        nu = nu_ind(Z); best = 0
        for m in range(d, 0, -1):
            if any(has_pim_K([x for x in Z if x[0] in P]) for P in itertools.combinations(avals, m)): best = m; break
        hist[d - nu] = hist.get(d - nu, 0) + 1
        if best != nu: bad += 1
    print('  supports %d, deficiency histogram %s, formula != brute force: %d' % (N, sorted(hist.items()), bad)); stamp('done')

# ---------------------------------------------------------------- linear algebra mod p
def inv_mod(A, p):
    n = len(A); M = [[x % p for x in A[i]] + [int(i == j) for j in range(n)] for i in range(n)]
    for c in range(n):
        pv = next((i for i in range(c, n) if M[i][c]), None)
        if pv is None: return None
        M[c], M[pv] = M[pv], M[c]; iv = pow(M[c][c], p - 2, p); M[c] = [x * iv % p for x in M[c]]
        for i in range(n):
            if i != c and M[i][c]: f = M[i][c]; M[i] = [(a - f * b) % p for a, b in zip(M[i], M[c])]
    return [r[n:] for r in M]
def matmul(X, Y, p): return [[sum(X[i][k] * Y[k][j] for k in range(len(Y))) % p for j in range(len(Y[0]))] for i in range(len(X))]
def det_mod(A, p):
    n = len(A); M = [[x % p for x in r] for r in A]; det = 1
    for c in range(n):
        pv = next((i for i in range(c, n) if M[i][c]), None)
        if pv is None: return 0
        if pv != c: M[c], M[pv] = M[pv], M[c]; det = -det
        det = det * M[c][c] % p; iv = pow(M[c][c], p - 2, p)
        for i in range(c + 1, n):
            f = M[i][c] * iv % p
            if f: M[i] = [(a - f * b) % p for a, b in zip(M[i], M[c])]
    return det % p
def group_matrices(cells, d, B, C, p):
    M = {}
    for (a, b, c) in cells:
        m = M.setdefault(a, [[0] * d for _ in range(d)])
        for j in range(d):
            if B[j][b]:
                for l in range(d): m[j][l] = (m[j][l] + B[j][b] * C[l][c]) % p
    return M
def is_full_restriction(cells, d, B, C, p):
    M = group_matrices(cells, d, B, C, p)
    if len(M) != d or any(M[q][j][l] for q in M for j in range(d) for l in range(d) if j != l): return False
    return det_mod([[M[q][j][j] for j in range(d)] for q in sorted(M)], p) != 0
def normalise(cells, d, B, C, p):
    """Qge gives (A, B, C) with image EQUIVALENT to <d>, A = identity; make the a-slices diagonal."""
    S = group_matrices(cells, d, B, C, p); us, ws = [], []
    for v in itertools.product(range(p), repeat=d):
        nz = [x for x in v if x]
        if not nz or nz[0] != 1: continue
        Mv = [[sum(v[q] * S[q][j][l] for q in range(d) if q in S) % p for l in range(d)] for j in range(d)]
        if rank_mod(Mv, p) == 1:
            j0 = next(j for j in range(d) if any(Mv[j])); w = Mv[j0]; l0 = next(l for l in range(d) if w[l]); iv = pow(w[l0], p - 2, p)
            us.append([Mv[j][l0] * iv % p for j in range(d)]); ws.append(w)
    assert len(us) == d
    U = [[us[m][j] for m in range(d)] for j in range(d)]; W = [[ws[m][j] for m in range(d)] for j in range(d)]
    return matmul(inv_mod(U, p), B, p), matmul(inv_mod(W, p), C, p)

def analyse(cells, d, B, C, p):
    """structure of a full restriction: J_p, ranks, group kinds, sigma-picks"""
    g = groups_of(cells); M = group_matrices(cells, d, B, C, p)
    bv = lambda x: tuple(B[j][x[1]] for j in range(d)); cv = lambda x: tuple(C[j][x[2]] for j in range(d))
    D = {q: [M[q][j][j] for j in range(d)] for q in g}; J = {q: frozenset(j for j in range(d) if D[q][j]) for q in g}
    kind = {}
    for q, G in g.items():
        if len(G) == 1: kind[q] = 'single'
        elif rank_mod(M[q], p) == 2: kind[q] = 'rank2'
        elif any(not any(bv(x)) or not any(cv(x)) for x in G): kind[q] = 'vanishing'
        else: kind[q] = 'cancellation'
    return g, M, D, J, kind, bv, cv
def supp(v): return frozenset(i for i, x in enumerate(v) if x)

def t3(N2=2500, N3=250):
    print('T3 rounds 680, 682, 687, 688, 689 on full restrictions (Qge witnesses, normalised)')
    for p, N, dmax, dimmax in ((2, N2, 3, 5), (3, N3, 3, 4)):
        rng = random.Random(30 + p)
        st = dict(supports=0, full=0, not_diag=0, rank_ne_J=0, not_unicyclic=0, vec_outside_J=0, clean=0, cancel_groups=0,
                  double_edges=0, double_edge_not_component=0, double_edge_shares_value_outside=0,
                  a_fail=0, b_fail=0, clean_no_sigma_pim=0, sigma_pick_systems=0, sigma_systems_sharing=0,
                  rowrep_tests=0, rowrep_mismatch=0, rowrep_ok=0, torus=0, torus_E_neg=0, torus_E0=0, torus_E0_shrinks=0,
                  torus_E0_not_full=0, minweight_monomial_checked=0)
        while st['supports'] < N:
            d = rng.choice((2, 3)) if dmax >= 3 else 2; nb = rng.randint(d, dimmax); k = rng.randint(d, 2 * d)
            Zl = random_tight(rng, d, nb, k)
            if value_degree(Zl) > 2: continue
            cells, dims = compress(Zl)
            if dims[0] != d or min(dims) < d or max(dims) > dimmax: continue
            st['supports'] += 1
            w = Qge({x: 1 for x in cells}, dims, d, p)
            if w is None: continue
            st['full'] += 1
            A, B, C = w; B, C = normalise(cells, d, B, C, p)
            assert is_full_restriction(cells, d, B, C, p)
            g, M, D, J, kind, bv, cv = analyse(cells, d, B, C, p)
            for q in g:
                if len(J[q]) != rank_mod(M[q], p): st['rank_ne_J'] += 1
                if kind[q] == 'rank2' and any(not supp(v) <= J[q] for x in g[q] for v in (bv(x), cv(x))): st['vec_outside_J'] += 1
                if kind[q] == 'cancellation': st['cancel_groups'] += 1
            # unicyclic components: union-find on [d], edges J_q
            par = list(range(d))
            def find(i):
                while par[i] != i: i = par[i]
                return i
            for q in g:
                l = sorted(J[q])
                if len(l) == 2: par[find(l[0])] = find(l[1])
            for r in set(find(i) for i in range(d)):
                if sum(1 for i in range(d) if find(i) == r) != sum(1 for q in g if find(min(J[q])) == r): st['not_unicyclic'] += 1
            clean = all(kind[q] != 'cancellation' for q in g); st['clean'] += clean
            vanishing = lambda x: not any(bv(x)) or not any(cv(x))
            # double edges
            for q1, q2 in itertools.combinations(sorted(g), 2):
                if J[q1] == J[q2] and len(J[q1]) == 2:
                    st['double_edges'] += 1
                    if any(J[q] & J[q1] for q in g if q not in (q1, q2)): st['double_edge_not_component'] += 1
                    inner = g[q1] + g[q2]
                    if any((y[1] == x[1] or y[2] == x[2]) and not vanishing(y) for x in inner for y in cells if y[0] not in (q1, q2)):
                        st['double_edge_shares_value_outside'] += 1
            # sigma-picks
            qs = sorted(g); found = False
            for perm in itertools.permutations(range(d)):
                if any(not D[q][perm[n]] for n, q in enumerate(qs)): continue
                opts = [[x for x in g[q] if bv(x)[perm[n]] and cv(x)[perm[n]]] for n, q in enumerate(qs)]
                for S in itertools.product(*opts):
                    st['sigma_pick_systems'] += 1; share = False
                    for (n1, x1), (n2, x2) in itertools.combinations(enumerate(S), 2):
                        if x1[1] == x2[1] or x1[2] == x2[2]:
                            share = True
                            if clean and not (J[x1[0]] == J[x2[0]] and len(J[x1[0]]) == 2): st['a_fail'] += 1
                    st['sigma_systems_sharing'] += share
                    Sset = set(S)
                    if clean:
                        for y in cells:
                            if y in Sset: continue
                            u, v = partner(cells, y, 1), partner(cells, y, 2)
                            if u in Sset and v in Sset: st['b_fail'] += 1
                    if not share and induced(cells, Sset): found = True
            if clean and not found: st['clean_no_sigma_pim'] += 1
            # round 682: row replacement (conditions (a), (b), (c) <=> still full)
            if p == 2:
                Dm = [D[q] for q in qs]; Dinv = inv_mod(Dm, p)
                for i in range(d):
                    for x in cells:
                        B2 = [list(r) for r in B]; C2 = [list(r) for r in C]
                        B2[i] = [int(b == x[1]) for b in range(dims[1])]; C2[i] = [int(c == x[2]) for c in range(dims[2])]
                        y, wv = partner(cells, x, 1), partner(cells, x, 2)
                        ca = all(C[l][z[2]] == 0 for z in (x, y) if z is not None for l in range(d) if l != i)
                        cb = all(B[l][z[1]] == 0 for z in (x, wv) if z is not None for l in range(d) if l != i)
                        cc = Dinv[i][qs.index(x[0])] != 0
                        st['rowrep_tests'] += 1; ok = is_full_restriction(cells, d, B2, C2, p); st['rowrep_ok'] += ok
                        if ok != (ca and cb and cc): st['rowrep_mismatch'] += 1
            # rounds 689 / 690: torus degeneration with the constant-sum labellings L and -L (K = 0)
            lab = [sorted(set(x[f] for x in Zl)) for f in range(3)]
            for sgn in (1, -1):
                La, Lb, Lc = ([sgn * v for v in lab[f]] for f in range(3))
                m = [min(Lb[b] for b in range(dims[1]) if B[i][b]) for i in range(d)]
                n = [min(Lc[c] for c in range(dims[2]) if C[i][c]) for i in range(d)]
                st['torus'] += 1
                if any(D[q][i] and -La[q] - m[i] - n[i] < 0 for q in qs for i in range(d)): st['torus_E_neg'] += 1
                E = sum(-La[q] for q in qs) - sum(m) - sum(n)
                if E < 0: st['torus_E_neg'] += 1
                if E == 0:
                    st['torus_E0'] += 1
                    B0 = [[B[i][b] if Lb[b] == m[i] else 0 for b in range(dims[1])] for i in range(d)]
                    C0 = [[C[i][c] if Lc[c] == n[i] else 0 for c in range(dims[2])] for i in range(d)]
                    if (B0, C0) != (B, C): st['torus_E0_shrinks'] += 1
                    if not is_full_restriction(cells, d, B0, C0, p): st['torus_E0_not_full'] += 1
        print('  F%d:' % p, st); stamp('done')

# ---------------------------------------------------------------- Lemma DE (auditor repair) and the counterexample to step (c)
def t4():
    print('T4 Lemma DE (auditor): a double edge {p, q} of rank-2 groups has sigma-picks without a shared value (tight Z)')
    tcache = {}
    def pattern_tight(mb, mc):
        key = (mb, mc)
        if key not in tcache:
            # cells x, x', y, y' = 0..3; b-values 0..3 identified along mb, c-values along mc
            bval = [0, 1, 2, 3]; cval = [0, 1, 2, 3]
            for (u, v) in mb: bval[v] = bval[u]
            for (u, v) in mc: cval[v] = cval[u]
            Z = [(0, bval[0], cval[0]), (0, bval[1], cval[1]), (1, bval[2], cval[2]), (1, bval[3], cval[3])]
            tcache[key] = tight(Z)[0]
        return tcache[key]
    def matchings(pairs):
        out = [()]
        for pr in pairs: out.append((pr,))
        for p1, p2 in itertools.combinations(pairs, 2):
            if p1[0] != p2[0] and p1[1] != p2[1]: out.append((p1, p2))
        return out
    for p, mode in ((3, 'exhaustive'), (5, 'random 400000'), (7, 'random 400000')):
        rng = random.Random(40 + p)
        vecs = [v for v in itertools.product(range(p), repeat=2)]
        mats = [(u, v) for u in vecs for v in vecs if (u[0] * v[1] - u[1] * v[0]) % p]
        units = [a for a in itertools.product(range(1, p), repeat=2)]
        def cvecs(bx, bx2, al):
            dl = (bx[0] * bx2[1] - bx2[0] * bx[1]) % p; iv = pow(dl, p - 2, p)
            return ((bx2[1] * al[0] * iv) % p, (-bx2[0] * al[1] * iv) % p), ((-bx[1] * al[0] * iv) % p, (bx[0] * al[1] * iv) % p)
        def configs():
            if mode == 'exhaustive':
                for Bp in mats:
                    for al in units:
                        for Bq in mats:
                            for be in units: yield Bp, al, Bq, be
            else:
                for _ in range(400000):
                    Bp = rng.choice(mats); al = rng.choice(units); be = rng.choice(units)
                    r = rng.random()   # bias towards shared vectors
                    Bq = rng.choice(mats) if r < 0.2 else rng.choice([m for m in ((Bp[1], Bp[0]), (Bp[0], rng.choice(vecs)), (rng.choice(vecs), Bp[0]), (Bp[1], rng.choice(vecs)), (rng.choice(vecs), Bp[1])) if (m[0][0] * m[1][1] - m[0][1] * m[1][0]) % p] or [rng.choice(mats)])
                    yield Bp, al, Bq, be
        cfg = pat = fail = fail_nontight = withshare = 0
        for Bp, al, Bq, be in configs():
            if (al[0] * be[1] - al[1] * be[0]) % p == 0: continue
            cfg += 1
            b = [Bp[0], Bp[1], Bq[0], Bq[1]]; c = list(cvecs(Bp[0], Bp[1], al)) + list(cvecs(Bq[0], Bq[1], be))
            # sanity: group matrices diagonal with the prescribed diagonals
            for (i0, dg) in ((0, al), (2, be)):
                Mm = [[(b[i0][j] * c[i0][l] + b[i0 + 1][j] * c[i0 + 1][l]) % p for l in range(2)] for j in range(2)]
                assert Mm == [[dg[0], 0], [0, dg[1]]]
            eb = [(u, v) for u in (0, 1) for v in (2, 3) if b[u] == b[v]]; ec = [(u, v) for u in (0, 1) for v in (2, 3) if c[u] == c[v]]
            if not eb and not ec: continue
            # sigma-picks: (u in p covering s, v in q covering 1 - s)
            picks = [(u, v) for s in (0, 1) for u in (0, 1) for v in (2, 3)
                     if b[u][s] and c[u][s] and b[v][1 - s] and c[v][1 - s]]
            for mb in matchings(eb):
                for mc in matchings(ec):
                    if set(mb) & set(mc): continue            # linear
                    if not mb and not mc: continue
                    pat += 1
                    ok = any((u, v) not in mb and (u, v) not in mc for (u, v) in picks)
                    if pattern_tight(mb, mc):
                        withshare += 1
                        if not ok: fail += 1; print('   FAILURE', p, Bp, al, Bq, be, mb, mc)
                    elif not ok: fail_nontight += 1
        print('  F%d (%s): configurations with invertible 2 x 2 block of D: %d; sharing patterns: %d (tight: %d); tight failures: %d; non-tight (parity) failures: %d'
              % (p, mode, cfg, pat, withshare, fail, fail_nontight)); stamp('')

def t5():
    print('T5 counterexample to step (c) of round 687 / step (d) of round 688 (auditor), F3, F5, F7')
    # a-values p, q, r = 0, 1, 2; cells P1, P2, Q1, Q2, W, W'
    Z = [(0, 0, 0), (0, 1, 1), (1, 2, 2), (1, 3, 3), (2, 0, 2), (2, 4, 4)]
    print('  Z =', Z, ' tight:', tight(Z)[0], ' linear:', is_linear(Z), ' value degree:', value_degree(Z), ' nu_ind:', nu_ind(Z))
    for p in (3, 5, 7):
        B = [[1, -1, 1, 0, 0], [0, 1, 1, 1, 0], [0, 0, 0, 0, 1]]     # columns b1 = e0, b2 = (-1,1,0), b3 = (1,1,0), b4 = e1, b5 = e2
        C = [[1, 0, 1, -1, 0], [1, 1, 0, -1, 0], [0, 0, 0, 0, 1]]    # columns c1 = (1,1,0), c2 = e1, c3 = e0, c4 = (-1,-1,0), c5 = e2
        B = [[x % p for x in r] for r in B]; C = [[x % p for x in r] for r in C]
        g, M, D, J, kind, bv, cv = analyse(Z, 3, B, C, p)
        Dm = [D[q] for q in sorted(D)]; A = inv_mod(Dm, p)
        # apply (A x B x C) to T_Z and compare with <3>
        img = {}
        for (a, b, c) in Z:
            for i in range(3):
                for j in range(3):
                    for l in range(3):
                        v = A[i][a] * B[j][b] * C[l][c]      # A = D^{-1}: (I x B x C) T_Z = sum_a e_a (x) diag(D[a])
                        if v: img[(i, j, l)] = (img.get((i, j, l), 0) + v) % p
        img = {k: v for k, v in img.items() if v}
        print('  F%d: full restriction: %s; image = <3>: %s; D = %s; kinds %s; J = %s'
              % (p, is_full_restriction(Z, 3, B, C, p), img == {(i, i, i): 1 for i in range(3)}, Dm, [kind[q] for q in sorted(kind)], [sorted(J[q]) for q in sorted(J)]))
    Zpq = [x for x in Z if x[0] in (0, 1)]
    S = {(0, 0, 0), (1, 2, 2)}
    print('  {P1, Q1} is a perfect induced matching of Z[{p, q}]:', induced(Zpq, S), ';  {P1, Q1, W\'} induced in Z:', induced(Z, S | {(2, 4, 4)}),
          ';  sigma-pick systems {P1, Q2, W\'}, {P2, Q1, W\'} induced:', induced(Z, {(0, 0, 0), (1, 3, 3), (2, 4, 4)}), induced(Z, {(0, 1, 1), (1, 2, 2), (2, 4, 4)}))
    stamp('done')

if __name__ == '__main__':
    todo = sys.argv[1:] or ['t1', 't2', 't3', 't4', 't5']
    for t in todo: globals()[t]()
