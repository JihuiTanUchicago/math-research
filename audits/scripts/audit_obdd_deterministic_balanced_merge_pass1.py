#!/usr/bin/env python3
"""Audit pass 1 (run 257) of
proofs/HARDNESS_MAGNIFICATION_OBDD_DETERMINISTIC_BALANCED_MERGE_CHATGPT.md (round 53).

Python 3 standard library only.  What is tested:

 T1  Section 8, rank is not submodular: f = [x1=x2][x3=x4].
 T2  Section 8, explicit width-three example (n = 8): ranks (3,4,4,4,4) of
     S = {4,5,6,8} and S minus one element; complement.
 T3  Lemma B node count: recursion N(d) against 4^d poly(d).
 T4  End-to-end toy implementation of Lemma A, Lemma B, Theorem C, Theorem D
     in which the ONLY replacement is: the GKST whitebox identity test of a
     sum of ROABPs is replaced by brute-force evaluation of the stored
     sum-of-ROABPs representation on the Boolean cube (never the input
     stream).  Checks: invariant <= w^2 terms, every term of width <= w,
     exact equality with the subtable at every node, the count
     c + r^2 c^2 of summands of E_r with explicit concatenated programs.
 T4b Same on instances of true width exactly w depending on all variables.
 T5  Controls: inputs outside the promise must return the failure flag
     (random functions; width w+1 functions run with parameter w), and the
     same inputs succeed with a larger parameter.
 T6  Theorem C with the balanced cut FORCED to be the cut S of T2 (which lies
     on no good path): the output must still be exact.
 T7  Section 7, derivative skeleton identity over Q on small instances.

Reusable: Term (ROABP with Boolean layer values), restrict, concat, lemma_a,
lemma_b, theorem_c, theorem_d, random_obdd.
"""
import itertools, random, sys, time
from fractions import Fraction

# ---------------------------------------------------------------- F2 helpers
def mmul(A, B):
    return [[sum(A[i][k] & B[k][j] for k in range(len(B))) & 1
             for j in range(len(B[0]))] for i in range(len(A))]

def minv(P):
    n = len(P)
    A = [row[:] + [1 if i == j else 0 for j in range(n)] for i, row in enumerate(P)]
    for c in range(n):
        p = next((r for r in range(c, n) if A[r][c]), None)
        if p is None:
            return None
        A[c], A[p] = A[p], A[c]
        for r in range(n):
            if r != c and A[r][c]:
                A[r] = [x ^ y for x, y in zip(A[r], A[c])]
    return [row[n:] for row in A]

def rank_bits(rows):
    piv = {}
    for v in rows:
        while v:
            h = v.bit_length() - 1
            if h in piv:
                v ^= piv[h]
            else:
                piv[h] = v
                break
    return len(piv)

# ------------------------------------------------------------- ROABP terms
class Term:
    """const * prod_i M_i(x_{order[i]}), first layer 1 x d, last layer d x 1.
    layers[i] = (M0, M1): values of the degree <= 1 matrix at 0 and at 1."""
    def __init__(self, order, layers, const=1):
        self.order = list(order); self.layers = list(layers); self.const = const
    def width(self):
        w = 1
        for M0, _ in self.layers:
            w = max(w, len(M0), len(M0[0]))
        return w
    def ev(self, asg):
        if not self.const:
            return 0
        cur = [[1]]
        for v, (M0, M1) in zip(self.order, self.layers):
            cur = mmul(cur, M1 if asg[v] else M0)
        return cur[0][0]
    def restrict(self, fix):
        order, layers, const = [], [], self.const
        pend = None                       # pending constant matrix on the left
        for v, (M0, M1) in zip(self.order, self.layers):
            if v in fix:
                M = M1 if fix[v] else M0
                pend = M if pend is None else mmul(pend, M)
            else:
                if pend is not None:
                    M0, M1 = mmul(pend, M0), mmul(pend, M1); pend = None
                order.append(v); layers.append((M0, M1))
        if pend is not None:
            if layers:
                M0, M1 = layers[-1]
                layers[-1] = (mmul(M0, pend), mmul(M1, pend))
            else:
                const &= pend[0][0]
        return Term(order, layers, const)

def concat(t1, t2):
    return Term(t1.order + t2.order, t1.layers + t2.layers, t1.const & t2.const)

def sum_ev(G, asg):
    return sum(t.ev(asg) for t in G) & 1

def table_of(G, vs):
    """Whitebox evaluation of the stored representation on the cube of vs."""
    tab = {}
    for bits in itertools.product((0, 1), repeat=len(vs)):
        tab[bits] = sum_ev(G, dict(zip(vs, bits)))
    return tab

# ------------------------------------------------------------------ Lemma A
STATS = {"maxterms_E": 0, "E_checks": 0, "lemmaA_calls": 0}

def lemma_a(tab, vs, S, w, G=None, check_E=False):
    """Truncated rank min(rank F_S, w+1) with pivots, by the residual E_r.
    tab: Boolean values of f on vs (from the stored representation)."""
    STATS["lemmaA_calls"] += 1
    Sset = set(S); B = [v for v in vs if v not in Sset]
    pos = {v: i for i, v in enumerate(vs)}
    def val(a, b):
        x = [0] * len(vs)
        for v, t in zip(S, a): x[pos[v]] = t
        for v, t in zip(B, b): x[pos[v]] = t
        return tab[tuple(x)]
    As = list(itertools.product((0, 1), repeat=len(S)))
    Bs = list(itertools.product((0, 1), repeat=len(B)))
    rows, cols, Pinv = [], [], []
    while True:
        r = len(rows)
        found = None
        Rb = {b: [val(ai, b) for ai in rows] for b in Bs}
        for a in As:
            La = [val(a, bj) for bj in cols]
            # y = L(a) P^{-1}
            y = [sum(La[j] & Pinv[j][i] for j in range(r)) & 1 for i in range(r)]
            for b in Bs:
                e = val(a, b) ^ (sum(y[i] & Rb[b][i] for i in range(r)) & 1)
                if e:
                    found = (a, b); break
            if found: break
        if check_E and G is not None and r >= 1:
            # explicit E_r as a sum of <= c + r^2 c^2 width-w programs
            c = len(G)
            E = list(G)
            for j in range(r):
                for i in range(r):
                    if Pinv[j][i]:
                        Lj = [t.restrict(dict(zip(B, cols[j]))) for t in G]
                        Ri = [t.restrict(dict(zip(S, rows[i]))) for t in G]
                        E += [concat(p, q) for p in Lj for q in Ri]
            assert len(E) <= c + r * r * c * c
            assert all(t.width() <= w for t in E), "E_r term too wide"
            for a in As[:8]:
                for b in Bs[:8]:
                    asg = dict(zip(S, a)); asg.update(zip(B, b))
                    La = [val(a, bj) for bj in cols]
                    y = [sum(La[j] & Pinv[j][i] for j in range(r)) & 1 for i in range(r)]
                    e = val(a, b) ^ (sum(y[i] & Rb[b][i] for i in range(r)) & 1)
                    assert sum_ev(E, asg) == e
            STATS["maxterms_E"] = max(STATS["maxterms_E"], len(E))
            STATS["E_checks"] += 1
        if found is None:
            return r, rows, cols, Pinv
        if r == w:
            return w + 1, None, None, None
        a, b = found
        assert a not in rows and b not in cols       # claim in the proof
        rows.append(a); cols.append(b)
        P = [[val(ai, bj) for bj in cols] for ai in rows]
        Pinv = minv(P)
        assert Pinv is not None                      # Schur complement claim

# ------------------------------------------------------------------ Lemma B
def lemma_b(G, vs, w, counter=None):
    """Single width-w ROABP of the sum G on variables vs, or None (failure).
    Returns a Term (possibly const 0)."""
    vs = list(vs); k = len(vs)
    tab = table_of(G, vs)
    if not any(tab.values()):
        return Term([], [], 0)
    if k == 0:
        return Term([], [], 1)
    cache = {}
    def good(U):
        key = frozenset(U)
        if key not in cache:
            S = [v for v in vs if v in key]
            cache[key] = lemma_a(tab, vs, S, w)
        return cache[key][0] <= w
    def path(U, V):
        if counter is not None: counter[0] += 1
        D = [v for v in vs if v in V and v not in U]
        d = len(D)
        if d == 0: return []
        if d == 1: return [D[0]]
        for extra in itertools.combinations(D, d // 2):
            W = U | set(extra)
            if good(W):
                p1 = path(U, W)
                if p1 is None: continue
                p2 = path(W, V)
                if p2 is None: continue
                return p1 + p2
        return None
    order = path(frozenset(), frozenset(vs))
    if order is None:
        return None
    pos = {v: i for i, v in enumerate(vs)}
    def val(asg):
        return tab[tuple(asg[v] for v in vs)]
    # pivots of every prefix
    piv = []
    for i in range(k + 1):
        U = order[:i]; C = order[i:]
        S = [v for v in vs if v in set(U)]
        r, rows, cols, Pinv = lemma_a(tab, vs, S, w)
        assert 1 <= r <= w
        Bv = [v for v in vs if v not in set(U)]
        rows = [dict(zip(S, a)) for a in rows]
        cols = [dict(zip(Bv, b)) for b in cols]
        piv.append((rows, cols, Pinv))
    layers = []
    for i in range(k):
        j = order[i]
        rows0, _, _ = piv[i]; rows1, cols1, Pinv1 = piv[i + 1]
        Ms = []
        for bit in (0, 1):
            M = []
            for a in rows0:
                y = []
                for b in cols1:
                    asg = dict(a); asg[j] = bit; asg.update(b)
                    y.append(val(asg))
                # coefficients c with c P1 = y, P1[l][h] = f(a'_l, b'_h)
                M.append([sum(y[h] & Pinv1[h][l] for h in range(len(y))) & 1
                          for l in range(len(rows1))])
            Ms.append(M)
        layers.append((Ms[0], Ms[1]))
    t = Term(order, layers, 1)
    assert t.width() <= w
    for bits, v in tab.items():
        assert t.ev(dict(zip(vs, bits))) == v, "Lemma B reconstruction wrong"
    return t

# ---------------------------------------------------------------- Theorem C
def theorem_c(G, vs, w, forced_S=None):
    vs = list(vs); k = len(vs)
    tab = table_of(G, vs)
    if not any(tab.values()):
        return []
    if k == 0:
        return [Term([], [], 1)]
    if k == 1:
        return [Term(vs, [([[tab[(0,)]]], [[tab[(1,)]]])], 1)]
    cands = [forced_S] if forced_S is not None else itertools.combinations(vs, k // 2)
    for S in cands:
        S = list(S)
        r, rows, cols, Pinv = lemma_a(tab, vs, S, w, G=G, check_E=(random.random() < 0.02))
        if r <= w:
            break
    else:
        return None                                     # failure flag
    B = [v for v in vs if v not in set(S)]
    Ls = [lemma_b([t.restrict(dict(zip(B, bj))) for t in G], S, w) for bj in cols]
    Rs = [lemma_b([t.restrict(dict(zip(S, ai))) for t in G], B, w) for ai in rows]
    if any(x is None for x in Ls + Rs):
        return None
    out = [concat(Ls[j], Rs[i]) for j in range(r) for i in range(r) if Pinv[j][i]]
    return out

# ---------------------------------------------------------------- Theorem D
def theorem_d(bits, n, w, check=True):
    """One pass over the table (list of 0/1 in lexicographic order, variable 0
    is the most significant address bit).  Returns a sum of <= w^2 terms or
    None.  The table is read once, left to right; the checks against
    subtables are audit instrumentation only."""
    stack = []                               # (height, lo index, representation)
    for idx, bit in enumerate(bits):
        node = (0, idx, [Term([], [], 1)] if bit else [])
        while stack and stack[-1][0] == node[0]:
            h, lo, G0 = stack.pop()
            G1 = node[2]
            k = h + 1
            j = n - k
            sel0 = Term([j], [([[1]], [[0]])], 1)
            sel1 = Term([j], [([[0]], [[1]])], 1)
            G = [concat(sel0, t) for t in G0] + [concat(sel1, t) for t in G1]
            assert len(G) <= 2 * w * w and all(t.width() <= w for t in G)
            vs = list(range(j, n))
            H = theorem_c(G, vs, w)
            if H is None:
                return None
            assert len(H) <= w * w, "term invariant violated"
            assert all(t.width() <= w for t in H), "width invariant violated"
            if check:
                for off, x in enumerate(itertools.product((0, 1), repeat=k)):
                    assert sum_ev(H, dict(zip(vs, x))) == bits[lo + off], "not exact"
            node = (k, lo, H)
        stack.append(node)
        assert len(stack) <= n + 1
    assert len(stack) == 1 and stack[0][0] == n
    return stack[0][2]

# ------------------------------------------------------------------ inputs
def random_obdd(n, w, rng):
    """Table of a random width-w OBDD read in a random hidden order."""
    perm = list(range(n)); rng.shuffle(perm)
    layers = [[(rng.randrange(w), rng.randrange(w)) for _ in range(w)] for _ in range(n)]
    acc = [rng.randrange(2) for _ in range(w)]
    if not any(acc): acc[0] = 1
    bits = []
    for x in itertools.product((0, 1), repeat=n):
        s = 0
        for lay, v in zip(layers, perm):
            s = lay[s][x[v]]
        bits.append(acc[s])
    return bits, perm

def cut_rank(bits, n, S):
    """Rank over F2 of the flattening; S: 0-indexed variables, 0 = MSB."""
    S = sorted(S); B = [v for v in range(n) if v not in S]
    rows = []
    for a in itertools.product((0, 1), repeat=len(S)):
        v = 0
        for b in itertools.product((0, 1), repeat=len(B)):
            x = [0] * n
            for p, t in zip(S, a): x[p] = t
            for p, t in zip(B, b): x[p] = t
            idx = int("".join(map(str, x)), 2)
            v = (v << 1) | bits[idx]
        rows.append(v)
    return rank_bits(rows)

def min_width(bits, n, wmax=6):
    """Smallest w such that some order has all prefix ranks <= w (subset DP)."""
    rk = {}
    for m in range(1 << n):
        rk[m] = cut_rank(bits, n, [i for i in range(n) if m >> i & 1])
    best = {0: rk[0]}
    for m in range(1, 1 << n):
        best[m] = max(rk[m], min(best[m & ~(1 << i)] for i in range(n) if m >> i & 1))
    return best[(1 << n) - 1]

# ------------------------------------------------------------------- tests
def T1():
    n = 4
    bits = [int(x[0] == x[1] and x[2] == x[3]) for x in itertools.product((0, 1), repeat=4)]
    r = [cut_rank(bits, n, S) for S in ([], [0], [2], [0, 2])]
    print("T1 ranks empty,{1},{3},{1,3}:", r, "width (min over orders):", min_width(bits, n))
    assert r == [1, 2, 2, 4] and r[1] + r[2] < r[3] + r[0]

EX = [[(0,2),(0,2),(2,0)], [(0,1),(1,1),(2,0)], [(0,1),(2,0),(2,2)], [(1,1),(1,1),(0,2)],
      [(1,2),(2,0),(2,2)], [(1,0),(1,2),(0,1)], [(2,2),(1,1),(2,1)], [(0,1),(0,0),(0,2)]]

def ex_bits():
    bits = []
    for x in itertools.product((0, 1), repeat=8):
        s = 0
        for lay, t in zip(EX, x):
            s = lay[s][t]
        bits.append(int(s == 0))
    return bits

def T2():
    bits = ex_bits()
    S = [3, 4, 5, 7]                       # {4,5,6,8} one-indexed
    r = [cut_rank(bits, 8, S)] + [cut_rank(bits, 8, [v for v in S if v != i]) for i in S]
    T = [0, 1, 2, 6]
    rT = cut_rank(bits, 8, T)
    rTp = [cut_rank(bits, 8, T + [i]) for i in S]
    pre = [cut_rank(bits, 8, list(range(i))) for i in range(9)]
    print("T2 ranks S, S-i:", r, " complement:", rT, " complement+i:", rTp, " prefix ranks:", pre)
    assert r == [3, 4, 4, 4, 4] and rT == 3 and rTp == [4, 4, 4, 4] and max(pre) <= 3

def T3():
    from math import comb
    N = {0: 1, 1: 1}
    worst = 0
    for d in range(2, 81):
        N[d] = 1 + comb(d, d // 2) * (N[d // 2] + N[d - d // 2])
        worst = max(worst, N[d] / (4.0 ** d))
    print("T3 max over d <= 80 of N(d)/4^d = %.4f ; N(d)/(4^d d) at 80: %.3e" % (worst, N[80] / 4.0 ** 80 / 80))
    assert worst <= 4

def T4(rng):
    tot = 0
    for (n, w, trials) in ((6, 2, 25), (7, 2, 10), (8, 2, 4), (6, 3, 12), (7, 3, 6), (8, 3, 3), (5, 4, 6)):
        t0 = time.time(); mx = 0
        for _ in range(trials):
            bits, perm = random_obdd(n, w, rng)
            H = theorem_d(bits, n, w)
            assert H is not None, "failure inside the promise"
            mx = max(mx, len(H)); tot += 1
        print("T4 n=%d w=%d: %d random hidden-order OBDDs reconstructed exactly, max terms at the root %d (bound %d), %.1f s"
              % (n, w, trials, mx, w * w, time.time() - t0))
    print("T4 explicit E_r checks: %d, max summands of E_r seen: %d; Lemma A calls: %d"
          % (STATS["E_checks"], STATS["maxterms_E"], STATS["lemmaA_calls"]))
    return tot

def T4b(rng):
    """Same as T4 on non-degenerate instances: true width exactly w (subset DP
    over all orders) and dependence on every variable."""
    for (n, w, trials) in ((6, 2, 20), (7, 2, 10), (8, 2, 4), (6, 3, 20), (7, 3, 10), (8, 3, 4), (7, 4, 4)):
        t0 = time.time(); mx = 0; done = 0; hist = {}
        while done < trials:
            bits, perm = random_obdd(n, w, rng)
            dep = all(any(bits[i] != bits[i ^ (1 << v)] for i in range(1 << n)) for v in range(n))
            if not dep or min_width(bits, n) != w: continue
            H = theorem_d(bits, n, w)
            assert H is not None, "failure inside the promise"
            mx = max(mx, len(H)); done += 1
            hist[len(H)] = hist.get(len(H), 0) + 1
        print("T4b n=%d w=%d: %d instances of true width exactly w depending on all variables: exact; root term counts %s (bound %d), %.1f s"
              % (n, w, trials, sorted(hist.items()), w * w, time.time() - t0))

def T5(rng):
    fails = 0; succ_bigger = 0; N = 0
    for _ in range(12):
        n = 6
        bits = [rng.randrange(2) for _ in range(1 << n)]
        mw = min_width(bits, n, 9)
        for w in (2, 3):
            H = theorem_d(bits, n, w)
            # soundness: any non-failure output is exact (asserted inside);
            # completeness: must succeed iff ... at least whenever mw <= w
            if mw > w:
                # a success outside the promise is allowed only if exact; record
                fails += (H is None)
                N += 1
            else:
                assert H is not None
    print("T5 random functions n=6 (true width > w): failure flag in %d of %d runs; every non-failure output exact" % (fails, N))
    k = 0; tried = 0
    while k < 8:
        bits, _ = random_obdd(6, 3, rng); tried += 1
        mw = min_width(bits, 6)
        if mw != 3: continue
        k += 1
        H2 = theorem_d(bits, 6, 2); H3 = theorem_d(bits, 6, 3)
        assert H3 is not None
        succ_bigger += (H2 is None)
    print("T5 width exactly 3 (subset DP), run with w=2: failure in %d of 8; with w=3: success in 8 of 8" % succ_bigger)
    return fails, N, succ_bigger

def T6():
    bits = ex_bits(); n = 8; w = 3
    # exact representation as a sum of single-point... use the true ROABP:
    layers = []
    for li, lay in enumerate(EX):
        Ms = []
        for bit in (0, 1):
            M = [[1 if lay[s][bit] == t else 0 for t in range(3)] for s in range(3)]
            Ms.append(M)
        layers.append(tuple(Ms))
    layers[0] = ([layers[0][0][0]], [layers[0][1][0]])
    fin = [[1], [0], [0]]
    layers[-1] = (mmul(layers[-1][0], fin), mmul(layers[-1][1], fin))
    G = [Term(list(range(8)), layers, 1)]
    for off, x in enumerate(itertools.product((0, 1), repeat=8)):
        assert sum_ev(G, dict(zip(range(8), x))) == bits[off]
    H = theorem_c(G, list(range(8)), 3, forced_S=[3, 4, 5, 7])
    assert H is not None and len(H) <= 9 and all(t.width() <= 3 for t in H)
    for off, x in enumerate(itertools.product((0, 1), repeat=8)):
        assert sum_ev(H, dict(zip(range(8), x))) == bits[off]
    print("T6 Theorem C with the forced cut S={4,5,6,8} (on no good path): exact, %d terms, orders of the terms:" % len(H),
          sorted(set(tuple(v + 1 for v in t.order) for t in H))[:3])
    H = theorem_d(bits, 8, 3)
    assert H is not None
    print("T6 Theorem D on the same table: exact, %d terms" % len(H))

def T7(rng):
    """f = L P^{-1} R with L_J = d_J f(x_S, z_B), R_I = d_I f(z_S, x_B),
    P = (d_I d_J f(z)), |I|,|J| <= w, over Q."""
    def dval(bits, n, x):
        # x[v] is 0/1 (Boolean), ('z', value) (evaluate at value) or ('d',) (differentiate)
        tot = Fraction(0)
        for idx, a in enumerate(itertools.product((0, 1), repeat=n)):
            if not bits[idx]: continue
            p = Fraction(1)
            for v in range(n):
                t = x[v]
                if t == 0 or t == 1:
                    if a[v] != t: p = 0; break
                elif t[0] == 'd':
                    p *= (1 if a[v] else -1)
                else:
                    p *= (t[1] if a[v] else 1 - t[1])
            tot += p
        return tot
    def qrank(M):
        M = [r[:] for r in M]; rk = 0
        for c in range(len(M[0]) if M else 0):
            p = next((r for r in range(rk, len(M)) if M[r][c] != 0), None)
            if p is None: continue
            M[rk], M[p] = M[p], M[rk]
            for r in range(len(M)):
                if r != rk and M[r][c] != 0:
                    f = M[r][c] / M[rk][c]
                    M[r] = [x - f * y for x, y in zip(M[r], M[rk])]
            rk += 1
        return rk
    def qsolve_inv(P):
        n = len(P)
        A = [list(map(Fraction, row)) + [Fraction(int(i == j)) for j in range(n)] for i, row in enumerate(P)]
        for c in range(n):
            p = next(r for r in range(c, n) if A[r][c] != 0)
            A[c], A[p] = A[p], A[c]
            d = A[c][c]; A[c] = [x / d for x in A[c]]
            for r in range(n):
                if r != c and A[r][c] != 0:
                    f = A[r][c]; A[r] = [x - f * y for x, y in zip(A[r], A[c])]
        return [row[n:] for row in A]
    done = 0
    while done < 6:
        n, w = 6, 2
        bits, perm = random_obdd(n, w, rng)
        if not any(bits): continue
        z = [Fraction(rng.randrange(-50, 50)) for _ in range(n)]
        # a balanced cut of rank <= w over Q (true rank by Boolean flattening over Q)
        ok = None
        for S in itertools.combinations(range(n), n // 2):
            B = [v for v in range(n) if v not in S]
            M = []
            for a in itertools.product((0, 1), repeat=len(S)):
                row = []
                for b in itertools.product((0, 1), repeat=len(B)):
                    x = [0] * n
                    for p, t in zip(S, a): x[p] = t
                    for p, t in zip(B, b): x[p] = t
                    row.append(Fraction(bits[int("".join(map(str, x)), 2)]))
                M.append(row)
            r = qrank(M)
            if r <= w:
                ok = (list(S), B, r); break
        if ok is None: continue
        S, B, r = ok
        subs = lambda V: [I for q in range(w + 1) for I in itertools.combinations(V, q)]
        IS, JS = subs(S), subs(B)
        def jet(I, J):
            x = [('z', z[v]) for v in range(n)]
            for v in I + J: x[v] = ('d',)
            return dval(bits, n, x)
        D = [[jet(I, J) for J in JS] for I in IS]
        rj = qrank(D)
        assert rj == r, ("jet rank differs from the cut rank", rj, r)
        # choose pivots greedily
        best = None
        for Isel in itertools.combinations(range(len(IS)), r):
            for Jsel in itertools.combinations(range(len(JS)), r):
                P = [[D[i][j] for j in Jsel] for i in Isel]
                if qrank(P) == r:
                    best = (Isel, Jsel, P); break
            if best: break
        Isel, Jsel, P = best
        Pinv = qsolve_inv(P)
        for xb in itertools.product((0, 1), repeat=n):
            L = []
            for j in Jsel:
                x = [('z', z[v]) for v in range(n)]
                for v in S: x[v] = xb[v]
                for v in JS[j]: x[v] = ('d',)
                L.append(dval(bits, n, x))
            R = []
            for i in Isel:
                x = [('z', z[v]) for v in range(n)]
                for v in B: x[v] = xb[v]
                for v in IS[i]: x[v] = ('d',)
                R.append(dval(bits, n, x))
            # P[i][j]; f = sum_{j,i} L_j Pinv[j][i] R_i
            val = sum(L[a] * Pinv[a][b] * R[b] for a in range(r) for b in range(r))
            assert val == bits[int("".join(map(str, xb)), 2)], "jet skeleton identity fails"
        done += 1
    print("T7 jet skeleton identity f = L P^{-1} R exact over Q on %d instances (n=6, w=2, random integer z)" % done)

if __name__ == "__main__":
    rng = random.Random(257)
    random.seed(257)
    t0 = time.time()
    T1(); T2(); T3()
    T6()
    T4(rng)
    T4b(rng)
    T5(rng)
    T7(rng)
    print("all assertions passed, %.1f s" % (time.time() - t0))
