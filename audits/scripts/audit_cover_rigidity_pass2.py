#!/usr/bin/env python3
"""Second AI audit, pass 2 (run 300): proofs/COVER_RIGIDITY_CLAUDE.md (R198, R202, R203).
Standard library only.

Dual form of R198 (derived by the auditor, see audits/AUDIT_COVER_RIGIDITY_CLAUDE.md, pass 2).
The span W of all slice terms alpha_i (x) F^{q x q}, beta_i (x)_2 F^{q x q}, gamma_i (x)_3 F^{q x q}
has annihilator U_1 (x) U_2 (x) U_3 with U_l the annihilator of the leg-l vectors. So <q> lies in W
iff  sum_j u_j v_j w_j = 0 for all u in U_1, v in U_2, w in U_3, i.e. iff U_3 is orthogonal to the
Hadamard product U_1 * U_2 = span{u * v}. Hence R198 is equivalent to

  (H)  for all subspaces U, V of F^q:  dim(U * V) >= dim U + dim V - q, with equality (and
       dim U + dim V >= q) only if U = F^S, V = F^{S'} are coordinate subspaces with S u S' = [q].

Modes:
  dual Q N       check (H) for ALL pairs of subspaces of GF(Q)^N (Q in 2,3,4,5,7,8,9).
  cross P N      prime P: recount the pass 1 numbers (sets of pairwise non-proportional leg
                 vectors with <N> in the span) through the dual criterion.
  blocks P N R   prime P: R random instances per composition: leg vectors = random bases of the
                 blocks of a random partition; the full affine solution space of (*) is computed
                 and R202 (vanishing pattern, all three legs) and the identity of R203
                 (sum_s a_s M_s[j, j] = e_j, M_s[j, j] = inverse basis matrix) are asserted on a
                 basis of the solution space translates.
"""
import sys, itertools, random, time

# ---------------------------------------------------------------- finite fields
def make_field(Q):
    primes = {2: (2, 1), 3: (3, 1), 4: (2, 2), 5: (5, 1), 7: (7, 1), 8: (2, 3), 9: (3, 2)}
    p, k = primes[Q]
    if k == 1:
        add = [[(a + b) % p for b in range(p)] for a in range(p)]
        mul = [[(a * b) % p for b in range(p)] for a in range(p)]
    else:
        # elements = base-p digit vectors of length k; irreducible polynomials
        irr = {4: [1, 1], 8: [1, 1, 0], 9: [1, 0]}[Q]   # x^k = -(irr[0] + irr[1] x + ...) low coefficients
        # x^2 = x + 1 (GF4); x^3 = x + 1 (GF8); x^2 = -1 = 2 (GF9: x^2 + 1 irreducible mod 3)
        red = {4: [1, 1], 8: [1, 1, 0], 9: [2, 0]}[Q]
        def dig(a):
            return [(a // p ** i) % p for i in range(k)]
        def und(d):
            return sum(d[i] * p ** i for i in range(k))
        add = [[und([(x + y) % p for x, y in zip(dig(a), dig(b))]) for b in range(Q)] for a in range(Q)]
        def mulf(a, b):
            da, db = dig(a), dig(b)
            prod = [0] * (2 * k - 1)
            for i in range(k):
                for j in range(k):
                    prod[i + j] = (prod[i + j] + da[i] * db[j]) % p
            for d in range(2 * k - 2, k - 1, -1):
                c = prod[d]; prod[d] = 0
                for i in range(k):
                    prod[d - k + i] = (prod[d - k + i] + c * red[i]) % p
            return und(prod[:k])
        mul = [[mulf(a, b) for b in range(Q)] for a in range(Q)]
    neg = [next(b for b in range(Q) if add[a][b] == 0) for a in range(Q)]
    inv = [0] + [next(b for b in range(Q) if mul[a][b] == 1) for a in range(1, Q)]
    # sanity: field axioms on the tables
    for a in range(Q):
        for b in range(Q):
            assert add[a][b] == add[b][a] and mul[a][b] == mul[b][a]
            for c in range(Q):
                assert mul[a][add[b][c]] == add[mul[a][b]][mul[a][c]]
                assert mul[a][mul[b][c]] == mul[mul[a][b]][c]
    return Q, add, mul, neg, inv

def rref(rows, F, ncols):
    Q, add, mul, neg, inv = F
    rows = [list(r) for r in rows]
    out = []; piv = []
    for c in range(ncols):
        pr = None
        for r in rows:
            if r[c] != 0:
                pr = r; break
        if pr is None:
            continue
        rows.remove(pr)
        s = inv[pr[c]]
        pr = [mul[s][x] for x in pr]
        def elim(r):
            if r[c] == 0:
                return r
            m = neg[r[c]]
            return [add[x][mul[m][y]] for x, y in zip(r, pr)]
        rows = [elim(r) for r in rows]
        out = [elim(r) for r in out]
        out.append(pr); piv.append(c)
    return out, piv

def rank(rows, F, ncols):
    return len(rref(rows, F, ncols)[0])

def nullspace(rows, F, ncols):
    Q, add, mul, neg, inv = F
    R, piv = rref(rows, F, ncols)
    free = [c for c in range(ncols) if c not in piv]
    basis = []
    for f in free:
        v = [0] * ncols; v[f] = 1
        for r, c in zip(R, piv):
            v[c] = neg[r[f]]
        basis.append(v)
    return basis

def all_subspaces(F, n):
    """All subspaces of GF(Q)^n as RREF bases (lists of rows)."""
    Q = F[0]
    for d in range(n + 1):
        for piv in itertools.combinations(range(n), d):
            free = [(i, c) for i in range(d) for c in range(piv[i] + 1, n) if c not in piv]
            for vals in itertools.product(range(Q), repeat=len(free)):
                rows = [[0] * n for _ in range(d)]
                for i in range(d):
                    rows[i][piv[i]] = 1
                for (i, c), v in zip(free, vals):
                    rows[i][c] = v
                yield rows

def is_coordinate(rows):
    return all(sum(1 for x in r if x) == 1 for r in rows)

def support(rows, n):
    return {c for r in rows for c in range(n) if r[c]}

# ---------------------------------------------------------------- mode dual
def mode_dual(Qf, n):
    F = make_field(Qf); mul = F[2]
    t0 = time.time()
    subs = list(all_subspaces(F, n))
    pairs = eq = 0; mindef = None
    for U in subs:
        for V in subs:
            dU, dV = len(U), len(V)
            if dU + dV < n:
                continue
            pairs += 1
            prods = [[mul[a][b] for a, b in zip(u, v)] for u in U for v in V]
            dP = rank(prods, F, n) if prods else 0
            defect = dP - (dU + dV - n)
            assert defect >= 0, ("(H) inequality violated", U, V)
            if defect == 0:
                eq += 1
                assert is_coordinate(U) and is_coordinate(V), ("equality, not coordinate", U, V)
                assert support(U, n) | support(V, n) == set(range(n)), ("supports do not cover", U, V)
    # number of equality pairs predicted: ordered pairs (S, S') of subsets with S u S' = [n]: 3^n
    assert eq == 3 ** n, eq
    print("dual: GF(%d)^%d subspaces %d, pairs with dim U + dim V >= n: %d, equality pairs %d = 3^%d, "
          "all coordinate with covering supports; time %.1f s" % (Qf, n, len(subs), pairs, eq, n, time.time() - t0))

# ---------------------------------------------------------------- mode cross
def mode_cross(p, n):
    F = make_field(p); mul = F[2]; add = F[1]
    pts = []                                  # projective points: first nonzero coordinate 1
    for v in itertools.product(range(p), repeat=n):
        nz = [x for x in v if x]
        if nz and nz[0] == 1:
            pts.append(list(v))
    tot = good = 0
    for a in range(n + 1):
        for b in range(n + 1 - a):
            c = n - a - b
            for A in itertools.combinations(pts, a):
                U1 = nullspace(A, F, n)
                for B in itertools.combinations(pts, b):
                    U2 = nullspace(B, F, n)
                    prods = [[mul[x][y] for x, y in zip(u, v)] for u in U1 for v in U2]
                    for C in itertools.combinations(pts, c):
                        tot += 1
                        U3 = nullspace(C, F, n)
                        ok = True
                        for pr in prods:
                            for w in U3:
                                s = 0
                                for x, y in zip(pr, w):
                                    s = add[s][mul[x][y]]
                                if s:
                                    ok = False; break
                            if not ok:
                                break
                        if ok:
                            good += 1
    print("cross: p = %d q = %d configurations of leg vectors %d with <q> in the span (dual criterion) %d"
          % (p, n, tot, good))

# ---------------------------------------------------------------- mode blocks
def mode_blocks(p, n, R, seed=20261219):
    F = make_field(p); Q, add, mul, neg, inv = F
    rnd = random.Random(seed)
    others = {0: (1, 2), 1: (0, 2), 2: (0, 1)}
    inst = 0; nullities = set(); checked = 0
    for a in range(n + 1):
        for b in range(n + 1 - a):
            c = n - a - b
            for _ in range(R):
                perm = list(range(n)); rnd.shuffle(perm)
                J = [sorted(perm[:a]), sorted(perm[a:a + b]), sorted(perm[a + b:])]
                terms = []                      # (leg, vector)
                for l in range(3):
                    m = len(J[l])
                    while True:
                        M = [[rnd.randrange(p) for _ in range(m)] for _ in range(m)]
                        if rank(M, F, m) == m:
                            break
                    for row in M:
                        v = [0] * n
                        for x, j in zip(row, J[l]):
                            v[j] = x
                        terms.append((l, v))
                assert len(terms) == n
                # unknowns: term t, matrix entry (j, k) over the other two legs (increasing order)
                nun = n * n * n
                eqs = []
                for i0 in range(n):
                    for i1 in range(n):
                        for i2 in range(n):
                            idx = (i0, i1, i2)
                            row = [0] * (nun + 1)
                            for t, (l, v) in enumerate(terms):
                                o1, o2 = others[l]
                                row[t * n * n + idx[o1] * n + idx[o2]] = v[idx[l]]
                            row[nun] = 1 if i0 == i1 == i2 else 0
                            eqs.append(row)
                Rr, piv = rref(eqs, F, nun + 1)
                assert nun not in piv, "(*) has no solution although the leg vectors are block bases"
                part = [0] * nun
                for r, cidx in zip(Rr, piv):
                    part[cidx] = r[nun]
                ker = nullspace([e[:nun] for e in eqs], F, nun)
                nullities.add(len(ker))
                sols = [part] + [[add[x][y] for x, y in zip(part, k)] for k in ker]
                for _ in range(5):              # random affine combinations as well
                    s = part[:]
                    for k in ker:
                        cf = rnd.randrange(p)
                        if cf:
                            s = [add[x][mul[cf][y]] for x, y in zip(s, k)]
                    sols.append(s)
                for s in sols:
                    for l in range(3):
                        o1, o2 = others[l]
                        tl = [(t, v) for t, (ll, v) in enumerate(terms) if ll == l]
                        for j in range(n):
                            for k in range(n):
                                if j in J[o1] or k in J[o2]:
                                    continue
                                # R202: vanishing off the J_l diagonal
                                if j != k:
                                    for t, v in tl:
                                        assert s[t * n * n + j * n + k] == 0, "R202 violated"
                                else:
                                    assert j in J[l]
                                    acc = [0] * n
                                    for t, v in tl:
                                        m = s[t * n * n + j * n + j]
                                        acc = [add[x][mul[m][y]] for x, y in zip(acc, v)]
                                    assert acc == [1 if i == j else 0 for i in range(n)], "R203 identity violated"
                        # R203: transversal with nonzero diagonal entries exists
                        if tl:
                            ok = any(all(s[tl[i][0] * n * n + sg[i] * n + sg[i]] != 0 for i in range(len(tl)))
                                     for sg in itertools.permutations(J[l]))
                            assert ok, "R203 transversal missing"
                    checked += 1
                inst += 1
    print("blocks: p = %d q = %d instances %d, solutions checked %d, dimensions of the solution space of (*) "
          "seen: %s; R202 pattern (three legs), R203 identity and transversal hold in all"
          % (p, n, inst, checked, sorted(nullities)))

if __name__ == "__main__":
    m = sys.argv[1]
    if m == "dual":
        mode_dual(int(sys.argv[2]), int(sys.argv[3]))
    elif m == "cross":
        mode_cross(int(sys.argv[2]), int(sys.argv[3]))
    elif m == "blocks":
        mode_blocks(int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]))
