#!/usr/bin/env python3
"""Second AI audit, pass 2 (run 270) of checklist items 17, 18, 19:
COUNTING_CUT_LIFT.md, CNF_CUT_OVERLAP.md, CONDITIONED_CONTRACTION.md.
Standard library only.  No code from audit_counting_notes.py (pass 1) and
none from experiments/check_counting_cut_lift.py.

New angles:
 17: sharpness of the truncation modulo 2^p for the inner-product matrix
     (Smith normal form over Z; exhaustive search modulo 4 at r = 2).
 18: tightness of w >= ceil(m / 2^k); rational rank against |I|.
 19: exact treewidth of the grid family by subset dynamic programming;
     selector search; edge cases q = 1 and both guard polarities.
"""
import itertools, random
from fractions import Fraction
from math import comb
random.seed(270)

# ------------------------------------------------------------------ tools
def smith_diag(M):
    """Diagonal of a Smith normal form over Z (up to sign and order is
    enough here: we only use the multiset of 2-adic valuations, which we
    make canonical by enforcing divisibility)."""
    A = [row[:] for row in M]
    n, m = len(A), len(A[0])
    diag = []
    t = 0
    while t < min(n, m):
        piv = None
        for i in range(t, n):
            for j in range(t, m):
                if A[i][j] != 0 and (piv is None or abs(A[i][j]) < abs(A[piv[0]][piv[1]])):
                    piv = (i, j)
        if piv is None:
            break
        i, j = piv
        A[t], A[i] = A[i], A[t]
        for row in A:
            row[t], row[j] = row[j], row[t]
        while True:
            p = A[t][t]
            dirty = False
            for i in range(t + 1, n):
                q = A[i][t] // p
                if q:
                    A[i] = [a - q * b for a, b in zip(A[i], A[t])]
                if A[i][t] != 0:
                    dirty = True
            for j in range(t + 1, m):
                q = A[t][j] // p
                if q:
                    for row in A:
                        row[j] -= q * row[t]
                if A[t][j] != 0:
                    dirty = True
            if not dirty:
                # divisibility of the remaining block by the pivot
                bad = None
                for i in range(t + 1, n):
                    for j in range(t + 1, m):
                        if A[i][j] % p != 0:
                            bad = i
                            break
                    if bad is not None:
                        break
                if bad is None:
                    break
                A[t] = [a + b for a, b in zip(A[t], A[bad])]
                dirty = True
            # move the smallest nonzero entry of row / column t to (t, t)
            best = (t, t)
            for i in range(t, n):
                if A[i][t] != 0 and abs(A[i][t]) < abs(A[best[0]][best[1]]):
                    best = (i, t)
            for j in range(t, m):
                if A[t][j] != 0 and abs(A[t][j]) < abs(A[best[0]][best[1]]):
                    best = (t, j)
            if best[1] == t:
                A[t], A[best[0]] = A[best[0]], A[t]
            else:
                for row in A:
                    row[t], row[best[1]] = row[best[1]], row[t]
        diag.append(abs(A[t][t]))
        t += 1
    return diag

def qrank(M):
    M = [[Fraction(v) for v in row] for row in M]
    r = 0
    for c in range(len(M[0])):
        p = next((i for i in range(r, len(M)) if M[i][c] != 0), None)
        if p is None:
            continue
        M[r], M[p] = M[p], M[r]
        inv = 1 / M[r][c]
        for i in range(len(M)):
            if i != r and M[i][c] != 0:
                f = M[i][c] * inv
                M[i] = [a - f * b for a, b in zip(M[i], M[r])]
        r += 1
    return r

# ------------------------------------------------------------------ item 17
def ip_matrix(r):
    return [[bin(x & y).count("1") & 1 for y in range(1 << r)] for x in range(1 << r)]

def test17():
    # (a) Smith form of the inner-product matrix: C(r, j) invariant factors
    #     equal to 2^(j-1), j = 1..r, and one zero.
    for r in range(1, 6):
        d = smith_diag(ip_matrix(r))
        want = sorted(2 ** (j - 1) for j in range(1, r + 1) for _ in range(comb(r, j)))
        assert sorted(d) == want, (r, d)
        for p in range(1, r + 2):
            alive = sum(1 for v in d if v % (2 ** p) != 0)
            assert alive == sum(comb(r, j) for j in range(1, min(p, r) + 1))
    print("17d Smith form of the inner-product matrix, r = 1..5: C(r,j) factors 2^(j-1); "
          "factors nonzero mod 2^p = sum_{j<=min(p,r)} C(r,j) for p = 1..r+1: OK")
    # (b) exhaustive, r = 2, p = 2: the nonzero 3x3 block is not a sum of two
    #     rank-one matrices modulo 4 (the bound says 3 terms are needed), and
    #     modulo 2 two terms suffice (bound 2).
    B = [[1, 0, 1], [0, 1, 1], [1, 1, 0]]
    def rank_one_set(mod):
        vs = list(itertools.product(range(mod), repeat=3))
        return vs, {tuple((u[i] * v[j]) % mod for i in range(3) for j in range(3)) for u in vs for v in vs}
    for mod, expect in ((4, False), (2, True)):
        vs, R1 = rank_one_set(mod)
        found = False
        for u in vs:
            for v in vs:
                res = tuple((B[i][j] - u[i] * v[j]) % mod for i in range(3) for j in range(3))
                if res in R1:
                    found = True
                    break
            if found:
                break
        assert found == expect
    print("17e r = 2: two separable terms modulo 4: none among all 4096 x 4096 pairs "
          "(arbitrary factors in Z/4); modulo 2: exist.  Matches the bounds 3 and 2")
    # (c) the determinant step of the auditor's proof: for random integer W,
    #     det(D_T - 2^p W) is nonzero (D_T = diagonal block of the S with
    #     1 <= |S| <= p).
    def det(M):
        M = [[Fraction(v) for v in row] for row in M]
        n = len(M); d = Fraction(1)
        for c in range(n):
            p = next((i for i in range(c, n) if M[i][c] != 0), None)
            if p is None:
                return Fraction(0)
            if p != c:
                M[c], M[p] = M[p], M[c]; d = -d
            d *= M[c][c]
            for i in range(c + 1, n):
                f = M[i][c] / M[c][c]
                if f:
                    M[i] = [a - f * b for a, b in zip(M[i], M[c])]
        return d
    cnt = 0
    for r in range(1, 5):
        for p in range(1, r + 1):
            T = [S for k in range(1, p + 1) for S in itertools.combinations(range(r), k)]
            for _ in range(20):
                W = [[random.randint(-3, 3) for _ in T] for _ in T]
                Dm = [[((-2) ** (len(T[i]) - 1) if i == j else 0) - (2 ** p) * W[i][j]
                       for j in range(len(T))] for i in range(len(T))]
                dv = det(Dm)
                assert dv != 0
                # exact 2-adic valuation = sum of (|S| - 1)
                val = 0; x = abs(int(dv))
                while x % 2 == 0:
                    x //= 2; val += 1
                assert val == sum(len(S) - 1 for S in T)
                cnt += 1
    print("17f det(D_T - 2^p W) != 0 with 2-adic valuation sum(|S|-1): %d random W OK" % cnt)

# ------------------------------------------------------------------ item 18
def cut_matrix(nx, ny, clauses):
    """clauses: list of dict var -> sign (sign 1 = positive literal);
    variables 0..nx-1 on the left, nx..nx+ny-1 on the right."""
    M = []
    for x in range(1 << nx):
        row = []
        for y in range(1 << ny):
            val = lambda v: (x >> v) & 1 if v < nx else (y >> (v - nx)) & 1
            ok = 1
            for c in clauses:
                if all(val(v) != s for v, s in c.items()):   # clause false
                    ok = 0
                    break
            row.append(ok)
        M.append(row)
    return M

def indep_sets(clauses):
    m = len(clauses)
    conflict = [[any(v in clauses[j] and clauses[j][v] != s for v, s in clauses[i].items())
                 for j in range(m)] for i in range(m)]
    out = []
    def rec(start, cur):
        out.append(tuple(cur))
        for i in range(start, m):
            if all(not conflict[i][j] for j in cur):
                rec(i + 1, cur + [i])
    rec(0, [])
    return out

def max_false(nx, ny, clauses):
    best = 0
    for a in range(1 << (nx + ny)):
        f = sum(1 for c in clauses if all(((a >> v) & 1) != s for v, s in c.items()))
        best = max(best, f)
    return best

def test18():
    # (a) tightness of w >= ceil(m / 2^k): all 2^k sign patterns on k variables
    for k, nx in ((2, 1), (3, 1), (3, 2), (4, 2)):
        ny = k - nx
        clauses = [dict((v, (pat >> v) & 1) for v in range(k)) for pat in range(1 << k)]
        w = max_false(nx, ny, clauses)
        I = indep_sets(clauses)
        M = cut_matrix(nx, ny, clauses)
        assert w == 1 and len(I) == (1 << k) + 1
        assert all(v == 0 for row in M for v in row)
    print("18c all 2^k sign patterns on k variables (k = 2, 3, 4): m = 2^k, w = 1 = m / 2^k, "
          "|I| = m + 1, M = 0: the first-moment bound is tight and |I| can exceed the rank by m + 1")
    # (b) random cuts: expansion over I reproduces M; rational rank <= |I|;
    #     max independent set = w; |I| >= 2^w
    n_cut = 0; strict = 0
    for _ in range(250):
        nx = random.randint(1, 4); ny = random.randint(1, 4)
        m = random.randint(1, 7)
        clauses = []
        for _ in range(m):
            lx = random.sample(range(nx), random.randint(1, min(2, nx)))
            ly = random.sample(range(nx, nx + ny), random.randint(1, min(2, ny)))
            clauses.append(dict((v, random.randint(0, 1)) for v in lx + ly))
        I = indep_sets(clauses)
        M = cut_matrix(nx, ny, clauses)
        for x in range(1 << nx):
            for y in range(1 << ny):
                a = x | (y << nx)
                tot = 0
                for S in I:
                    if all(all(((a >> v) & 1) != s for v, s in clauses[i].items()) for i in S):
                        tot += (-1) ** len(S)
                assert tot == M[x][y]
        w = max_false(nx, ny, clauses)
        k = max(len(c) for c in clauses)
        assert max(len(S) for S in I) == w
        assert w >= -(-m // 2 ** k) and len(I) >= 2 ** w
        rk = qrank(M)
        assert rk <= len(I)
        strict += rk < len(I)
        n_cut += 1
    print("18d %d random cuts (width <= 4, m <= 7): expansion over independent sets = M, "
          "max independent set = w >= ceil(m/2^k), |I| >= 2^w, rational rank <= |I| "
          "(strict in %d)" % (n_cut, strict))
    # (c) the product example with both orientations of the pairs
    for m in range(1, 5):
        clauses = [{i: 1, m + i: 1} for i in range(m)]
        M = cut_matrix(m, m, clauses)
        assert qrank(M) == 2 ** m and len(indep_sets(clauses)) == 2 ** m
    print("18e clauses x_i or y_i, m = 1..4: rank 2^m = |I| (no conflicts)")

# ------------------------------------------------------------------ item 19
def brute_count(n, clauses):
    return sum(1 for a in range(1 << n)
               if all(any(((a >> v) & 1) == s for v, s in c) for c in clauses))

def residual(clauses, assign):
    out = []
    for c in clauses:
        if any(v in assign and assign[v] == s for v, s in c):
            continue
        out.append(tuple((v, s) for v, s in c if v not in assign))
    return out

def components(vars_, clauses):
    parent = {v: v for v in vars_}
    def find(v):
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        return v
    for c in clauses:
        vs = [v for v, _ in c]
        for v in vs[1:]:
            parent[find(v)] = find(vs[0])
    comp = {}
    for v in vars_:
        comp.setdefault(find(v), []).append(v)
    return list(comp.values())

def conditioned_count(n, clauses, S):
    """The algorithm of the note; returns (count, largest component met)."""
    total = 0; b = 0
    rest = [v for v in range(n) if v not in S]
    for bits in itertools.product((0, 1), repeat=len(S)):
        assign = dict(zip(S, bits))
        res = residual(clauses, assign)
        if any(len(c) == 0 for c in res):
            # still record component sizes: the hypothesis is on every assignment
            b = max(b, max((len(c) for c in components(rest, [c for c in res if c])), default=0))
            continue
        prod = 1
        for comp in components(rest, res):
            b = max(b, len(comp))
            idx = {v: i for i, v in enumerate(comp)}
            local = [c for c in res if c[0][0] in idx]
            cnt = 0
            for a in range(1 << len(comp)):
                if all(any(((a >> idx[v]) & 1) == s for v, s in c) for c in local):
                    cnt += 1
            prod *= cnt
        total += prod
    return total, b

def grid_family(q, zpol, extra):
    """variables: cell (i, j) -> i*q + j, selector z = q*q.  Row clauses are
    guarded by the literal (z, zpol), column clauses by (z, 1 - zpol)."""
    z = q * q
    cell = lambda i, j: i * q + j
    rows, cols = [], []
    for i in range(q):
        R = []
        for j in range(q - 1):
            R.append(((cell(i, j), random.randint(0, 1)), (cell(i, j + 1), random.randint(0, 1))))
        for _ in range(extra):
            if q >= 2:
                a, b = random.sample(range(q), 2)
                R.append(((cell(i, a), random.randint(0, 1)), (cell(i, b), random.randint(0, 1))))
            else:
                R.append(((cell(i, 0), random.randint(0, 1)),))
        rows.append(R)
    for j in range(q):
        C = []
        for i in range(q - 1):
            C.append(((cell(i, j), random.randint(0, 1)), (cell(i + 1, j), random.randint(0, 1))))
        for _ in range(extra):
            if q >= 2:
                a, b = random.sample(range(q), 2)
                C.append(((cell(a, j), random.randint(0, 1)), (cell(b, j), random.randint(0, 1))))
            else:
                C.append(((cell(0, j), random.randint(0, 1)),))
        cols.append(C)
    clauses = [c + ((z, zpol),) for R in rows for c in R] + [c + ((z, 1 - zpol),) for C in cols for c in C]
    return clauses, rows, cols

def local_count(q, vars_, clauses):
    idx = {v: i for i, v in enumerate(vars_)}
    return sum(1 for a in range(1 << q)
               if all(any(((a >> idx[v]) & 1) == s for v, s in c) for c in clauses))

def treewidth(n, adj):
    """Exact treewidth by the subset recurrence
    TW(S) = min_{v in S} max(TW(S - v), |Q(S - v, v)|),
    Q(S, v) = vertices outside S + v reachable from v through S."""
    full = (1 << n) - 1
    def Q(S, v):
        seen = 1 << v; stack = [v]; out = 0
        while stack:
            u = stack.pop()
            nb = adj[u] & ~seen
            seen |= nb
            out |= nb & ~S
            inner = nb & S
            while inner:
                low = inner & -inner
                stack.append(low.bit_length() - 1)
                inner ^= low
        return bin(out & ~(1 << v)).count("1")
    TW = [0] * (1 << n)
    for S in range(1, 1 << n):
        best = n
        T = S
        while T:
            low = T & -T
            v = low.bit_length() - 1
            T ^= low
            prev = S ^ low
            if TW[prev] >= best:
                continue
            val = max(TW[prev], Q(prev, v))
            if val < best:
                best = val
        TW[S] = best
    return TW[full]

def primal(n, clauses):
    adj = [0] * n
    for c in clauses:
        for v, _ in c:
            for u, _ in c:
                if u != v:
                    adj[v] |= 1 << u
    return adj

def test19():
    # (a) grid family: formula of the note, both guard polarities, extra
    #     nonneighbour clauses, q = 1, 2, 3
    n_f = 0
    for q in (1, 2, 3):
        for zpol in (0, 1):
            for extra in (0, 1, 2):
                if q == 1 and extra == 0:
                    continue          # no clause at all
                for _ in range(6):
                    clauses, rows, cols = grid_family(q, zpol, extra)
                    n = q * q + 1
                    pr = 1
                    for i in range(q):
                        pr *= local_count(q, [i * q + j for j in range(q)], rows[i])
                    pc = 1
                    for j in range(q):
                        pc *= local_count(q, [i * q + j for i in range(q)], cols[j])
                    bc = brute_count(n, clauses)
                    assert bc == pr + pc
                    cnt, b = conditioned_count(n, clauses, [q * q])
                    assert cnt == bc and b <= q
                    if q >= 2:
                        assert b == q
                    n_f += 1
    print("19d grid family, q = 1, 2, 3, both guard polarities, 0 to 2 extra clauses per line: "
          "count = prod #R_i + prod #C_j = brute force = conditioning on z with b = q: %d formulas OK" % n_f)
    # (b) selector search: which single variables give residual components <= q
    for q in (2, 3):
        clauses, _, _ = grid_family(q, 1, 1)
        n = q * q + 1
        good = []
        for v in range(n):
            cnt, b = conditioned_count(n, clauses, [v])
            assert cnt == brute_count(n, clauses)
            if b <= q:
                good.append(v)
        assert q * q in good
        print("19e q = %d: single variables whose two residual formulas have components <= q: %s "
              "(z = %d)" % (q, good, q * q))
    # (c) exact treewidth of the primal graph
    for q in (2, 3, 4):
        clauses, _, _ = grid_family(q, 1, 0)
        n = q * q + 1
        adj = primal(n, clauses)
        # connected, contains the grid
        for i in range(q):
            for j in range(q):
                if j + 1 < q:
                    assert adj[i * q + j] >> (i * q + j + 1) & 1
                if i + 1 < q:
                    assert adj[i * q + j] >> ((i + 1) * q + j) & 1
        tw = treewidth(n, adj)
        gadj = [a & ~(1 << (q * q)) for a in adj[:q * q]]
        twg = treewidth(q * q, gadj)
        assert tw >= q - 1 and twg >= q - 1
        print("19f q = %d: exact treewidth of the primal graph = %d, of the grid alone = %d "
              "(note claims >= %d)" % (q, tw, twg, q - 1))
    # (d) the general statement on random formulas with a random S, b measured
    n_r = 0
    for _ in range(200):
        n = random.randint(1, 9)
        m = random.randint(0, 12)
        clauses = []
        for _ in range(m):
            vs = random.sample(range(n), random.randint(1, min(3, n)))
            clauses.append(tuple((v, random.randint(0, 1)) for v in vs))
        S = random.sample(range(n), random.randint(0, n))
        cnt, b = conditioned_count(n, clauses, S)
        assert cnt == brute_count(n, clauses)
        n_r += 1
    print("19g conditioning algorithm = brute force on %d random formulas (width <= 3, random S, "
          "empty clauses and free variables included)" % n_r)

if __name__ == "__main__":
    test17()
    test18()
    test19()
    print("ALL CHECKS PASSED")
