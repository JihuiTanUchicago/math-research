#!/usr/bin/env python3
"""Audit run 258, pass 1 of proofs/HARDNESS_MAGNIFICATION_DISJ_QUANTIFIER_AND_FAST_FORWARD_CHATGPT.md
(round 51). Standard library only. Tests of Theorem C (injective Horner hash, linear recurrence),
Lemma 2 (width-three OBDD pair of a 3-CNF), Lemma 3 (fast-forwarding) and the (ii) -> (i) pipeline
of Theorem D on toy sizes. Lemma 1, Theorems A, B, E and Corollary B1 are checked by reasoning only."""
import random, itertools, time
t0 = time.time(); rnd = random.Random(25802)

# ---------- binary matrices as lists of row bitmasks
def mmul(A, B, r):
    cols = [sum(((B[i] >> j) & 1) << i for i in range(r)) for j in range(r)]
    return [sum((bin(A[i] & cols[j]).count("1") & 1) << j for j in range(r)) for i in range(r)]
def madd(A, B): return [a ^ b for a, b in zip(A, B)]
def mvec(A, v): return sum((bin(A[i] & v).count("1") & 1) << i for i in range(len(A)))
def ident(r): return [1 << i for i in range(r)]

# ---------- layered OBDDs: order = list of variables (variable j has weight 2^j in int(a));
# layers[t][state] = (succ0, succ1); final layer maps to terminals 0/1 through acc (set of states)
def random_obdd(n, w):
    order = list(range(n)); rnd.shuffle(order)
    layers = [[(rnd.randrange(w), rnd.randrange(w)) for _ in range(w)] for _ in range(n)]
    acc = set(s for s in range(w) if rnd.random() < .5) or {0}
    return order, layers, acc
def obdd_eval(ob, a):
    order, layers, acc = ob; s = 0
    for t, j in enumerate(order): s = layers[t][s][(a >> j) & 1]
    return 1 if s in acc else 0
def table(ob, n): return [obdd_eval(ob, a) for a in range(2 ** n)]

def P_X(ob, A, r, n):
    """Lemma 3: sum over accepted a of A^(M-1-int(a)), by the recursion W = B_j W_u0 + W_u1."""
    order, layers, acc = ob
    B = [A]
    for j in range(1, n): B.append(mmul(B[-1], B[-1], r))
    zero = [0] * r
    W = [ident(r) if s in acc else zero for s in range(len(layers[0]))]
    for t in range(n - 1, -1, -1):
        j = order[t]
        W = [madd(mmul(B[j], W[u0], r), W[u1]) for (u0, u1) in layers[t]]
    return W[0], mmul(B[n - 1], B[n - 1], r)  # P_X(A), A^M

def direct(A, v, z, stream):
    for bit in stream: z = mvec(A, z) ^ (v if bit else 0)
    return z

# ---------- T1 Lemma 3 against the expanded stream (random matrices, singular ones included)
cnt = sing = 0
for trial in range(300):
    n = rnd.randint(2, 6); r = rnd.randint(1, 6); M = 2 ** n
    A = [rnd.randrange(2 ** r) for _ in range(r)]
    if trial % 5 == 0: A[0] = 0
    v = rnd.randrange(2 ** r); z0 = rnd.randrange(2 ** r)
    X = random_obdd(n, 3); Y = random_obdd(n, 3)
    PX, AM = P_X(X, A, r, n); PY, _ = P_X(Y, A, r, n)
    assert mvec(AM, z0) ^ mvec(PX, v) == direct(A, v, z0, table(X, n))
    ff = mvec(mmul(AM, AM, r), z0) ^ mvec(AM, mvec(PX, v)) ^ mvec(PY, v)
    assert ff == direct(A, v, z0, table(X, n) + table(Y, n)); cnt += 1
    if len({mvec(A, x) for x in range(2 ** r)}) < 2 ** r: sing += 1
print("T1 Lemma 3: fast-forwarded state = state after the expanded stream, single table and x||y, %d instances (n <= 6, r <= 6, two random width-3 OBDDs with different orders; %d singular A)" % (cnt, sing))
# control: the recursion with B_j on the wrong branch must fail
def P_wrong(ob, A, r, n):
    order, layers, acc = ob; B = [A]
    for j in range(1, n): B.append(mmul(B[-1], B[-1], r))
    W = [ident(r) if s in acc else [0] * r for s in range(len(layers[0]))]
    for t in range(n - 1, -1, -1):
        W = [madd(W[u0], mmul(B[order[t]], W[u1], r)) for (u0, u1) in layers[t]]
    return W[0]
bad = 0
for trial in range(100):
    n, r = 4, 4; A = [rnd.randrange(16) for _ in range(4)]; v = rnd.randrange(1, 16); X = random_obdd(n, 3)
    PX, AM = P_X(X, A, r, n)
    if mvec(P_wrong(X, A, r, n), v) != mvec(PX, v): bad += 1
print("T1 control: B_j attached to the 1-branch disagrees in %d of 100" % bad)

# ---------- T2 Theorem C: injective alpha exists, count of bad alpha, linear recurrence
def gfmul(a, b, m, poly):
    res = 0
    while b:
        if b & 1: res ^= a
        a <<= 1; b >>= 1
        if a >> m & 1: a ^= poly
    return res
def irreducible(poly, m):
    def pmod(a, b):
        db = b.bit_length()
        while a.bit_length() >= db: a ^= b << (a.bit_length() - db)
        return a
    return all(pmod(poly, d) for d in range(2, 2 ** (m // 2 + 1)))
n = 2; M = 4; L = 3; fam = rnd.sample(range(1, 2 ** (2 * M)), 2 ** L)  # 8 tables of 8 bits
r = 2 * L + n + 3
poly = next(q for q in range(2 ** r + 1, 2 ** (r + 1), 2) if irreducible(q, r))
badc = 0; good = None
for alpha in range(2 ** r):
    hs = set()
    for T in fam:
        z = 0
        for i in range(2 * M): z = gfmul(alpha, z, r, poly) ^ ((T >> i) & 1)
        hs.add(z)
    if len(hs) < len(fam): badc += 1
    elif good is None and alpha > 1: good = alpha
assert badc < 2 ** (2 * L + n + 1) < 2 ** r and good is not None
Amat = [0] * r
for j in range(r):
    col = gfmul(good, 1 << j, r, poly)
    for i in range(r):
        if col >> i & 1: Amat[i] |= 1 << j
for T in fam:
    z = 0
    for i in range(2 * M): z = gfmul(good, z, r, poly) ^ ((T >> i) & 1)
    assert z == direct(Amat, 1, 0, [(T >> i) & 1 for i in range(2 * M)])
print("T2 Theorem C: n=2, 8 random tables, r=%d: %d bad alpha of %d (bound 2^%d); Horner update = F_2-linear recurrence z <- A z + e_0 T[i] on the family" % (r, badc, 2 ** r, 2 * L + n + 1))
print("T2 control: single parity bit (r = 1) injective on the family: %s" % (len({bin(T).count('1') & 1 for T in fam}) == len(fam)))

# ---------- T3 Lemma 2: the two width-three OBDDs of a 3-CNF
def cnf_obdds(clauses, nvars, n):
    """occurrence variable o = 3c + k holds the value of the VARIABLE of literal k of clause c."""
    occ = [(c, k) for c in range(len(clauses)) for k in range(3)]; N = len(occ); pad = list(range(N, n))
    # X: states 0 = clause not yet satisfied, 1 = satisfied, 2 = reject
    layersX = []
    for (c, k) in occ:
        var, sign = clauses[c][k]; lay = []
        for s in range(3):
            succ = []
            for bit in (0, 1):
                if s == 2: succ.append(2); continue
                sat = (s == 1) or (bit == sign)
                succ.append((0 if sat else 2) if k == 2 else (1 if sat else 0))
            lay.append(tuple(succ))
        layersX.append(lay)
    X = (list(range(N)) + pad, layersX + [[(s, s) for s in range(3)]] * len(pad), {0})
    # Y: grouped by variable; states 0 = first copy was 0 (or fresh), 1 = first copy was 1, 2 = reject
    orderY = []; layersY = []
    for vv in range(nvars):
        group = [3 * c + k for (c, k) in occ if clauses[c][k][0] == vv]
        for idx, o in enumerate(group):
            last = idx == len(group) - 1; lay = []
            for s in range(3):
                succ = []
                for bit in (0, 1):
                    if s == 2: succ.append(2); continue
                    if idx == 0: ok, val = True, bit
                    else: ok, val = (bit == s), s
                    succ.append(2 if not ok else (0 if last else val))
                lay.append(tuple(succ))
            orderY.append(o); layersY.append(lay)
    Y = (orderY + pad, layersY + [[(s, s) for s in range(3)]] * len(pad), {0})
    return X, Y
def reach_width(ob, n):
    order, layers, acc = ob; cur = {0}; w = 1
    for lay in layers:
        cur = {lay[s][b] for s in cur for b in (0, 1)}; w = max(w, len(cur))
    return w
sat_c = unsat_c = 0; pipe = 0
for trial in range(60):
    nv = rnd.choice((2, 3)); nc = rnd.choice((2, 3)) if trial % 2 else 3
    clauses = [[(rnd.randrange(nv), rnd.randint(0, 1)) for _ in range(3)] for _ in range(nc)]
    if trial % 6 == 0:  # force unsatisfiable instances: x, not x as padded clauses
        clauses = [[(0, 1)] * 3, [(0, 0)] * 3] + clauses[:1]; nc = len(clauses)
    n = 3 * nc + 1  # one dummy variable
    X, Y = cnf_obdds(clauses, nv, n)
    assert reach_width(X, n) <= 3 and reach_width(Y, n) <= 3
    assert sorted(X[0]) == sorted(Y[0]) == list(range(n))
    tx, ty = table(X, n), table(Y, n)
    inter = any(a and b for a, b in zip(tx, ty))
    sat = any(all(any(asg[v] == s for v, s in cl) for cl in clauses) for asg in itertools.product((0, 1), repeat=nv))
    assert inter == sat
    # common accepted addresses = satisfying assignments (times the dummy variable)
    assert sum(a and b for a, b in zip(tx, ty)) == 2 * sum(all(any(asg[v] == s for v, s in cl) for cl in clauses) for asg in itertools.product((0, 1), repeat=nv) if all(any(clauses[c][k][0] == v for c in range(nc) for k in range(3)) or asg[v] == 0 for v in range(nv)))
    sat_c += sat; unsat_c += not sat
    # (ii) -> (i) pipeline on a random recurrence: the state on which the decoder would run
    r = 5; A = [rnd.randrange(32) for _ in range(r)]; v = rnd.randrange(32); z0 = rnd.randrange(32)
    PX, AM = P_X(X, A, r, n); PY, _ = P_X(Y, A, r, n)
    assert mvec(mmul(AM, AM, r), z0) ^ mvec(AM, mvec(PX, v)) ^ mvec(PY, v) == direct(A, v, z0, tx + ty); pipe += 1
print("T3 Lemma 2: %d formulas (%d satisfiable, %d not): both diagrams have at most 3 reachable states per layer, read every variable once, intersect iff satisfiable, and the common addresses are exactly the satisfying assignments" % (sat_c + unsat_c, sat_c, unsat_c))
print("T3 Theorem D (ii) -> (i): state computed from the two descriptions = state after the 2M-bit stream, %d instances (M up to 2^10)" % pipe)

# ---------- T4 Theorem E: width-two singleton diagram and the decoding a = 2^m + int(u)
for trial in range(50):
    n = rnd.randint(3, 9); a = rnd.randrange(1, 2 ** n)
    layers = [[((0 if (a >> j) & 1 == 0 else 1), (0 if (a >> j) & 1 == 1 else 1)), (1, 1)] for j in range(n)]
    ob = (list(range(n)), layers, {0}); tb = table(ob, n)
    assert sum(tb) == 1 and tb[a] == 1
    m = a.bit_length() - 1; u = a - 2 ** m
    assert tb.index(1) == 2 ** m + u and 0 <= u < 2 ** m and 2 ** n - a - 1 == len(tb[a + 1:])
print("T4 Theorem E: singleton e_a has a width-2 diagram; first 1 at position 2^m + int(u), 2^n - a - 1 simulation steps remain (50 instances)")
print("all assertions passed, %.1f s" % (time.time() - t0))
