#!/usr/bin/env python3
"""Audit pass 1 of proofs/MONOTONE_HYPERPLANE_OUTPUT_CERTIFICATE_TRUNCATION_CHATGPT.md (ChatGPT round 28).

Standard library only.  Run: python3 audits/scripts/audit_output_certificate_truncation_pass1.py

T1  Section 2: gatewise truncated certificate families on random monotone DAGs equal the semantic
    g_lo, g_hi; g_lo <= g <= g_hi; exactness on short-certificate inputs; inequality (1) on every edge;
    positive certificates of size <= 2^h for AND-depth h.
T2  Section 1 (imported from round 27, which has no audit): d0 = 2A/r exactly and B <= 4, by exact
    integration in p, on small matrices with nonzero columns.
T3  Section 3: with fully independent masks (identity matrix) the certified-pivot event has exactly the same
    conditional probability under U_i = 1 and U_i = 0 (epsilon = 0), for random adaptive query trees;
    E[U_i C_i | p] = E[(1-U_i) C_i | p] / (1-p); sum_i E U_i C_i <= 2 sum_i E (1-U_i) C_i <= 2B <= 8.
    With a matrix whose columns are only t-wise independent: the transcript law is the same under U_i = 0, 1
    and the residual masks are exactly T-wise independent for T = t-q-1, and NOT (T+1)-wise (control).
T4  Section 4: certificate sizes of thresholds on critical edges, residual certificates after q queries,
    the beta identity (exact), and r * Pr[|X| = a-1 | u] at the extreme values of h.
T5  Section 5: the completion argument, exhaustively at r = 8.
"""
import itertools, math, random, sys
from fractions import Fraction as Fr

random.seed(28)

def popc(x):
    return bin(x).count("1")

# ---------------------------------------------------------------- monotone DAGs
def random_dag(r, ngates, with_const=True):
    """gates: list of ('in', i) | ('c', 0/1) | ('and', a, b) | ('or', a, b); output = last gate."""
    g = [('in', i) for i in range(r)]
    if with_const:
        g += [('c', 0), ('c', 1)]
    for _ in range(ngates):
        a = random.randrange(len(g)); b = random.randrange(len(g))
        g.append((random.choice(['and', 'or']), a, b))
    return g

def eval_dag(g, r):
    """truth tables (as python ints over 2^r inputs) of all gates"""
    N = 1 << r
    full = (1 << N) - 1
    tts = []
    for gate in g:
        if gate[0] == 'in':
            i = gate[1]
            t = 0
            for x in range(N):
                if x >> i & 1:
                    t |= 1 << x
        elif gate[0] == 'c':
            t = full if gate[1] else 0
        elif gate[0] == 'and':
            t = tts[gate[1]] & tts[gate[2]]
        else:
            t = tts[gate[1]] | tts[gate[2]]
        tts.append(t)
    return tts

def minimalize(fam):
    fam = set(fam)
    return {s for s in fam if not any((t != s and t & s == t) for t in fam)}

def families(g, L, prune):
    """truncated positive and negative certificate families, gate by gate (Section 2)."""
    pos, neg = [], []
    for gate in g:
        if gate[0] == 'in':
            P = {1 << gate[1]}; Nn = {1 << gate[1]}
        elif gate[0] == 'c':
            P = {0} if gate[1] else set()
            Nn = set() if gate[1] else {0}
        else:
            a, b = gate[1], gate[2]
            if gate[0] == 'or':
                P = pos[a] | pos[b]
                Nn = {s | t for s in neg[a] for t in neg[b]}
            else:
                P = {s | t for s in pos[a] for t in pos[b]}
                Nn = neg[a] | neg[b]
        P = {s for s in P if popc(s) <= L}
        Nn = {s for s in Nn if popc(s) <= L}
        if prune:
            P = minimalize(P); Nn = minimalize(Nn)
        pos.append(P); neg.append(Nn)
    return pos, neg

def t1():
    r = 6; N = 1 << r; full = N - 1
    cases = 0; edges = 0; uncovered = 0
    for trial in range(400):
        g = random_dag(r, random.randrange(1, 14), with_const=(trial % 3 == 0))
        tts = eval_dag(g, r)
        tt = tts[-1]
        val = [tt >> x & 1 for x in range(N)]
        # semantic c_1, c_0
        c1 = [None] * N; c0 = [None] * N
        for x in range(N):
            if val[x]:
                best = None
                y = x
                while True:
                    if val[y] and (best is None or popc(y) < best):
                        best = popc(y)
                    if y == 0:
                        break
                    y = (y - 1) & x
                c1[x] = best
            else:
                best = None
                absent = full ^ x
                c = absent
                while True:
                    if not val[full ^ c] and (best is None or popc(c) < best):
                        best = popc(c)
                    if c == 0:
                        break
                    c = (c - 1) & absent
                c0[x] = best
        for L in range(0, 5):
            for prune in (False, True):
                pos, neg = families(g, L, prune)
                for gi in (len(g) - 1,):
                    P, Nn = pos[gi], neg[gi]
                    for x in range(N):
                        lo = int(any(s & x == s for s in P))
                        hi = int(not any(s & x == 0 for s in Nn))
                        slo = int(val[x] == 1 and c1[x] <= L)
                        shi = int(not (val[x] == 0 and c0[x] <= L))
                        assert lo == slo and hi == shi, (g, L, prune, x)
                        assert lo <= val[x] <= hi
                cases += 1
            # inequality (1) on all edges, with the semantic functions
            for x in range(N):
                for e in range(r):
                    if x >> e & 1:
                        continue
                    y = x | 1 << e
                    dg = val[y] - val[x]
                    dlo = int(val[y] == 1 and c1[y] <= L) - int(val[x] == 1 and c1[x] <= L)
                    dhi = int(not (val[y] == 0 and c0[y] <= L)) - int(not (val[x] == 0 and c0[x] <= L))
                    rem = int(dg == 1 and c1[y] > L and c0[x] > L)
                    assert dlo >= 0 and dhi >= 0
                    assert dg <= dlo + dhi + rem
                    edges += 1; uncovered += rem
        # AND-depth claim
        h = []
        for gate in g:
            if gate[0] in ('in', 'c'):
                h.append(0)
            else:
                h.append(max(h[gate[1]], h[gate[2]]) + (1 if gate[0] == 'and' else 0))
        mx = max([c for c in c1 if c is not None], default=0)
        assert mx <= 2 ** h[-1]
    print("T1 gatewise families = semantic g_lo, g_hi (with and without pruning), sandwich, (1) on %d edges "
          "(%d charged to the remainder), c_1 <= 2^h: %d (circuit, L, pruning) cases OK" % (edges, uncovered, cases))

# ---------------------------------------------------------------- the auxiliary law R
def Imom(a, b, cache={}):
    """int_{1/4}^{1/2} 4 p^a (1-p)^b dp, exact"""
    if (a, b) not in cache:
        s = Fr(0)
        for j in range(b + 1):
            n = a + j + 1
            s += math.comb(b, j) * (-1) ** j * (Fr(1, 2) ** n - Fr(1, 4) ** n) / n
        cache[(a, b)] = 4 * s
    return cache[(a, b)]

def random_monotone_tt(r):
    g = random_dag(r, random.randrange(3, 12), with_const=False)
    tt = eval_dag(g, r)[-1]
    return [tt >> x & 1 for x in range(1 << r)]

def masks_of(M, k, r):
    """for each u in F_2^k the bitmask U (bit i = u.M_i); M = list of column bitmasks"""
    out = []
    for u in range(1 << k):
        U = 0
        for i in range(r):
            if popc(u & M[i]) & 1:
                U |= 1 << i
        out.append(U)
    return out

def subsets(mask):
    s = mask
    while True:
        yield s
        if s == 0:
            return
        s = (s - 1) & mask

def t2():
    done = 0
    for (k, r) in ((3, 5), (3, 6), (4, 6), (2, 5)):
        for _ in range(6):
            M = [random.randrange(1, 1 << k) for _ in range(r)]
            Us = masks_of(M, k, r)
            val = random_monotone_tt(r)
            full = (1 << r) - 1
            A = Fr(0); B = Fr(0)
            for U in Us:
                H = full ^ U; h = popc(H)
                for X in subsets(H):
                    w = Imom(popc(X), h - popc(X)) / (1 << k)
                    for i in range(r):
                        if not X >> i & 1 and val[X | 1 << i] - val[X]:
                            if U >> i & 1:
                                A += w
                            else:
                                B += w
            d0 = Fr(0)
            for e in range(r):
                for U in Us:
                    if U >> e & 1:
                        H = full ^ U; h = popc(H)
                        for X in subsets(H):
                            d0 += Fr(1, r) / (1 << (k - 1)) * Imom(popc(X), h - popc(X)) * (val[X | 1 << e] - val[X])
            assert d0 == 2 * A / r, (d0, A)
            assert B <= 4
            done += 1
    # normalisation of Imom
    assert Imom(0, 0) == 1
    print("T2 d0 = 2A/r exactly and B <= 4 on %d random (matrix with nonzero columns, monotone g) pairs: OK" % done)

# ---------------------------------------------------------------- Section 3
def random_tree(coords, q):
    """adaptive query tree: nested dict or None (stop)"""
    if q == 0 or not coords or random.random() < 0.2:
        return None
    j = random.choice(coords)
    rest = [c for c in coords if c != j]
    return (j, random_tree(rest, q - 1), random_tree(rest, q - 1))

def run_tree(tree, X):
    Q = 0
    while tree is not None:
        j, t0, t1_ = tree
        Q |= 1 << j
        tree = t1_ if X >> j & 1 else t0
    return Q

def certified(val, r, i, X, Q, L):
    """C_i for input X (X_i = 0), queried set Q: positive certificate A for g_{tau,1}, negative C for
    g_{tau,0} on the residual coordinates, A selected, C absent, |A| + |C| <= L."""
    full = (1 << r) - 1
    res = full ^ Q ^ (1 << i)
    fixed1 = X & Q
    sel = X & res; absent = res ^ sel
    a = min((popc(A) for A in subsets(sel) if val[A | fixed1 | 1 << i]), default=None)
    if a is None:
        return 0
    c = min((popc(C) for C in subsets(absent) if not val[(res ^ C) | fixed1]), default=None)
    if c is None:
        return 0
    return int(a + c <= L)

def t3():
    r = 5; full = (1 << r) - 1
    ps = [Fr(1, 4), Fr(1, 3), Fr(2, 5), Fr(1, 2)]
    n_id = 0; strict = 0
    for _ in range(60):
        val = random_monotone_tt(r)
        q = random.choice([0, 1, 2, 3])
        L = random.choice([1, 2, 3, 4])
        trees = [random_tree([c for c in range(r) if c != i], q) for i in range(r)]
        for p in ps:
            totU = Fr(0); totN = Fr(0); Bp = Fr(0)
            for i in range(r):
                EU = Fr(0); EN = Fr(0)
                # identity matrix: U uniform on {0,1}^r, X = thinning of the complement of U
                for U in range(1 << r):
                    H = full ^ U; h = popc(H)
                    for X in subsets(H):
                        if X >> i & 1:
                            continue
                        w = p ** popc(X) * (1 - p) ** (h - popc(X)) / (1 << r)
                        Q = run_tree(trees[i], X)
                        C = certified(val, r, i, X, Q, L)
                        D = val[X | 1 << i] - val[X]
                        assert C <= D
                        if U >> i & 1:
                            EU += w * C
                        else:
                            EN += w * C; Bp += w * D
                # Pr[U_i=1, X_i=0] = 1/2, Pr[U_i=0, X_i=0] = (1-p)/2
                assert EU / Fr(1, 2) == EN / ((1 - p) / 2), (EU, EN)
                assert EU == EN / (1 - p)
                totU += EU; totN += EN
                n_id += 1
            assert totU <= 2 * totN <= 2 * Bp
            if totU > 0:
                strict += 1
    print("T3a identity matrix (epsilon = 0): Pr[C_i | U_i=1, X_i=0] = Pr[C_i | U_i=0, X_i=0] exactly in %d "
          "(g, tree, L, i, p) cases; sum E U_i C_i <= 2 sum E (1-U_i) C_i <= 2 B(p) (nonzero in %d)" % (n_id, strict))
    # t-wise independent matrix: columns e1..e5 and e1+...+e5 (any 5 of the 6 are independent), t = 5
    k = 5; r = 6; full = (1 << r) - 1
    M = [1 << j for j in range(5)] + [31]
    Us = masks_of(M, k, r)
    p = Fr(1, 3)
    checked = 0; control_fail = 0
    for _ in range(12):
        q = 2; T = 5 - q - 1
        i = random.randrange(r)
        tree = random_tree([c for c in range(r) if c != i], q)
        # joint law of (U, theta) restricted: enumerate U and thinning theta on all coordinates
        law = {0: {}, 1: {}}       # b -> transcript -> probability
        resid = {0: {}, 1: {}}     # b -> (transcript, queried masks) -> dict residual-mask -> prob
        for U in Us:
            b = U >> i & 1
            H = full ^ U
            for X in subsets(H):
                if X >> i & 1:
                    continue
                w = p ** popc(X) * (1 - p) ** (popc(H) - popc(X))
                Q = run_tree(tree, X)
                tau = (Q, X & Q)
                law[b][tau] = law[b].get(tau, 0) + w
                key = (tau, U & Q)
                d = resid[b].setdefault(key, {})
                d[U] = d.get(U, 0) + w
        n0 = sum(law[0].values()); n1 = sum(law[1].values())
        for tau in set(law[0]) | set(law[1]):
            assert law[0].get(tau, 0) / n0 == law[1].get(tau, 0) / n1
        for b in (0, 1):
            for (tau, UQ), d in resid[b].items():
                Q = tau[0]
                res = [c for c in range(r) if c != i and not Q >> c & 1]
                tot = sum(d.values())
                for size in (T, T + 1):
                    if size > len(res):
                        continue
                    for sub in itertools.combinations(res, size):
                        cnt = {}
                        for U, w in d.items():
                            key = tuple(U >> c & 1 for c in sub)
                            cnt[key] = cnt.get(key, 0) + w
                        unif = all(cnt.get(key, 0) == tot / (1 << size) for key in itertools.product((0, 1), repeat=size))
                        if size == T:
                            assert unif
                            checked += 1
                        elif not unif:
                            control_fail += 1
    assert control_fail > 0
    print("T3b t-wise matrix (r = 6, t = 5, q <= 2): transcript law identical under U_i = 0, 1; residual masks "
          "uniform on every T = t-q-1 coordinates given (U_i, transcript, queried masks) in %d checks; "
          "(T+1)-wise uniformity fails in %d (control, when the tree makes 2 queries)" % (checked, control_fail))

# ---------------------------------------------------------------- Section 4
def binom_tail_ge(n, x, j):
    """P[Bin(n, x) >= j], floats via lgamma"""
    lx, l1 = math.log(x), math.log1p(-x)
    s = 0.0
    for m in range(j, n + 1):
        s += math.exp(math.lgamma(n + 1) - math.lgamma(m + 1) - math.lgamma(n - m + 1) + m * lx + (n - m) * l1)
    return min(1.0, s)

def t4():
    # certificate sizes on critical edges, and residual certificates
    r = 8; a = 3; full = (1 << r) - 1
    val = [int(popc(x) >= a) for x in range(1 << r)]
    n = 0
    for X in range(1 << r):
        if popc(X) != a - 1:
            continue
        for i in range(r):
            if X >> i & 1:
                continue
            Y = X | 1 << i
            c1 = min(popc(A) for A in subsets(Y) if val[A])
            c0 = min(popc(C) for C in subsets(full ^ X) if not val[full ^ C])
            assert c1 == a and c0 == r - a + 1
            for q in (0, 1, 2):
                for Qs in itertools.combinations([c for c in range(r) if c != i], q):
                    Q = sum(1 << c for c in Qs)
                    res = full ^ Q ^ (1 << i)
                    fixed1 = X & Q
                    sel = X & res; absent = res ^ sel
                    aa = min(popc(A) for A in subsets(sel) if val[A | fixed1 | 1 << i])
                    cc = min(popc(C) for C in subsets(absent) if not val[(res ^ C) | fixed1])
                    assert aa == a - 1 - popc(fixed1) >= a - 1 - q
                    assert cc == popc(absent) == r - 1 - q - (a - 1 - popc(fixed1)) >= r - a - q
                    assert aa + cc == r - 1 - q
                    n += 1
    print("T4a thresholds (r = 8, a = 3): c_1(Y) = a, c_0(X) = r-a+1 on every critical edge; residual "
          "certificates after q <= 2 queries have |A| + |C| = r-1-q exactly: %d cases OK" % n)
    # beta identity, exact
    for h in range(1, 13):
        for j in range(0, h + 1):
            lhs = math.comb(h, j) * Imom(j, h - j)
            def cdf(x):
                return sum(math.comb(h + 1, m) * x ** m * (1 - x) ** (h + 1 - m) for m in range(j + 1, h + 2))
            rhs = Fr(4, h + 1) * (cdf(Fr(1, 2)) - cdf(Fr(1, 4)))
            assert lhs == rhs
    print("T4b Pr[|X| = j | u] = 4/(h+1) * Pr[Beta(j+1, h-j+1) in [1/4, 1/2]] exactly for h <= 12: OK")
    print("T4c r * Pr[|X| = a-1 | u] with a = floor(r/6), at h = ceil(3r/8) and h = floor(5r/8):")
    for r in (24, 48, 96, 144, 512, 1024, 4096, 16384):
        a = r // 6
        out = []
        for h in (-(-3 * r // 8), 5 * r // 8):
            j = a - 1
            mass = binom_tail_ge(h + 1, 0.5, j + 1) - binom_tail_ge(h + 1, 0.25, j + 1)
            out.append("h=%d: beta mass %.4f, r*Pr = %.4f" % (h, mass, 4.0 * r / (h + 1) * mass))
        print("     r=%d a=%d: %s" % (r, a, "; ".join(out)))

# ---------------------------------------------------------------- Section 5
def t5():
    r = 8; a = 3; full = (1 << r) - 1
    V = 0b11            # block V = {0, 1}
    n = 0
    for X in range(1 << r):
        if popc(X) < a or X & V == V:
            continue
        # every revealed set R containing V with fewer than a selected bits seen admits a completion of weight a-1
        for R in subsets(full ^ V):
            R |= V
            seen = popc(X & R)
            if seen >= a:
                continue
            unseen = full ^ R
            need = a - 1 - seen
            assert 0 <= need <= popc(unseen)       # a completion of weight exactly a-1 exists
            # on it, the absent bit of V is pivotal, so S_V is not empty while S_V(X) is empty
            comp = X & R
            bits = [c for c in range(r) if unseen >> c & 1][:need]
            for c in bits:
                comp |= 1 << c
            assert popc(comp) == a - 1 and comp & R == X & R
            assert any((not comp >> v & 1) for v in (0, 1))
            n += 1
    print("T5 exact-query obstruction (r = 8, a = 3, |V| = 2): every transcript with fewer than a selected bits "
          "has a completion of weight a-1 with a pivotal absent bit in V: %d (input, revealed set) cases OK" % n)

if __name__ == "__main__":
    t1(); t2(); t3(); t4(); t5()
    print("ALL TESTS PASSED")
