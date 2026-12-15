#!/usr/bin/env python3
"""Audit pass 1 of proofs/MONOTONE_FRACTIONAL_DIRECT_SUM_ADAPTIVE_FACES_CHATGPT.md (ChatGPT round 14).
Standard library only, exact rational arithmetic. Tests:
 F1 Lemma (1): for random pairs (Uhat, Vhat) of nonnegative combinations of monotone functions with
    |Uhat - Vhat - f| <= eps, every negative x, every I, several E and shifts a: the bins, the tests H_i, the
    alternating identity, monotonicity of all components, number of cuts c(a), mean of c(a) = d/h
 F2 proof of (2): the path through the blocks (restriction is exactly f_i, telescoping sum of d_i <= A)
 F3 proof of (3): every threshold of the block outputs, representation with mean negative mass <= A/h
 F4 duality: sum c_g g^d = f^d, g^d monotone
 F5 Section 4: the formula [|y|>D] OR AND_phi (C_phi OR H(z_phi)) equals g on small graphs; the injectivity
    probability; minterm sizes of H
 F6 Section 3: iteration (4)/(5) run on an example with the exact local quantities d (not Lambda)
"""
import itertools, random, math
from fractions import Fraction as Fr
random.seed(14)

def monotone_functions(n):
    N = 1 << n
    res = []
    def rec(x, tt):
        if x == N:
            res.append(tt); return
        # value 0 allowed if no subset has value 1; value 1 always allowed (upward closure checked at subsets)
        low = 0
        for i in range(n):
            if (x >> i) & 1 and (tt >> (x ^ (1 << i))) & 1:
                low = 1
        rec(x + 1, tt | (1 << x))
        if not low:
            rec(x + 1, tt)
    rec(0, 0)
    return res

def is_monotone_vals(vals, n):
    for x in range(1 << n):
        for i in range(n):
            if not (x >> i) & 1 and vals[x] > vals[x | (1 << i)]:
                return False
    return True

n = 4
N = 1 << n
MON = [g for g in monotone_functions(n) if g]
assert len(MON) == 167
NONCONST = [g for g in MON if not (g & 1)]

def rand_combo(k, total):
    gs = random.sample(MON, k)
    ws = [Fr(random.randint(1, 9)) for _ in gs]
    s = sum(ws)
    return [(w * total / s, g) for w, g in zip(ws, gs)]

def evalc(combo):
    return [sum((w for w, g in combo if (g >> x) & 1), Fr(0)) for x in range(N)]

def lemma1(Uh, Vh, fv, x, I, Efun, eps, shifts):
    """Checks the proof of (1) for one face. Returns d. Uh, Vh, fv: value lists on the cube; I: list of coords."""
    h = 1 - 4 * eps
    ys = []
    for bitsel in range(1 << len(I)):
        y = 0
        for j, i in enumerate(I):
            if (bitsel >> j) & 1: y |= 1 << i
        ys.append(y)
    g = {y: (1 if (fv[x | y] or Efun(y)) else 0) for y in ys}
    assert g[0] == 0
    vh = {y: Vh[x | y] - Vh[x] for y in ys}
    uh = {y: Uh[x | y] - Vh[x] for y in ys}
    assert all(v >= 0 for v in vh.values())
    d = max(vh[y] for y in ys if g[y] == 0)
    def mono(fn):
        for y in ys:
            for i in I:
                if not (y >> i) & 1 and fn[y] > fn[y | (1 << i)]:
                    return False
        return True
    csum = Fr(0)
    for a in shifts:
        a = a * h
        c = int((d + a) // h)
        A = [None] * (c + 2)
        A[0] = {y: 1 for y in ys}; A[c + 1] = {y: 0 for y in ys}
        for i in range(1, c + 1):
            A[i] = {y: (1 if vh[y] >= i * h - a else 0) for y in ys}
            assert mono(A[i]) and A[i][0] == 0
        B = []
        for i in range(c + 1):
            H = {y: (1 if (Efun(y) or uh[y] >= i * h - a + 1 - 2 * eps) else 0) for y in ys}
            assert mono(H)
            for y in ys:
                if A[i][y] == 1 and A[i + 1][y] == 0:
                    assert H[y] == g[y], "H_i disagrees with g on its bin"
            Bi = {y: (1 if (A[i + 1][y] or (A[i][y] and H[y])) else 0) for y in ys}
            assert mono(Bi)
            B.append(Bi)
        for y in ys:
            assert sum(Bi[y] for Bi in B) - sum(A[i][y] for i in range(1, c + 1)) == g[y]
        csum += c
    mean = csum / len(shifts)
    assert abs(mean - d / h) <= Fr(1, len(shifts)) + Fr(1, 10 ** 9), (mean, d / h)
    return d

def weight(y): return bin(y).count("1")

def F1():
    faces = 0
    M = 16
    shifts = [Fr(2 * j + 1, 2 * M) for j in range(M)]
    for trial in range(40):
        f = random.choice([g for g in NONCONST if g != (1 << N) - 1])
        eps = random.choice([Fr(1, 9), Fr(1, 16), Fr(1, 40)])
        Amass = Fr(random.randint(0, 5), random.randint(1, 3))
        V = rand_combo(random.randint(1, 6), Amass) if Amass else []
        Vv = evalc(V)
        Uv = [Vv[x] + ((f >> x) & 1) for x in range(N)]
        # perturbations of size <= eps/2 each, keeping both monotone nonnegative combinations
        p1 = random.choice(MON); p2 = random.choice(MON)
        Uh = [Uv[x] + eps / 2 * ((p1 >> x) & 1) for x in range(N)]
        Vh = [Vv[x] + eps / 2 * ((p2 >> x) & 1) for x in range(N)]
        fv = [(f >> x) & 1 for x in range(N)]
        assert all(abs(Uh[x] - Vh[x] - fv[x]) <= eps for x in range(N))
        assert is_monotone_vals(Uh, n) and is_monotone_vals(Vh, n)
        for x in range(N):
            if fv[x]: continue
            zeros = [i for i in range(n) if not (x >> i) & 1]
            for r in range(1, len(zeros) + 1):
                for I in itertools.combinations(zeros, r):
                    Es = [lambda y: 0, lambda y: weight(y) > 1, lambda y: weight(y) > 2]
                    e = random.choice(NONCONST)
                    Es.append(lambda y, e=e: (e >> y) & 1)
                    for Efun in Es:
                        d = lemma1(Uh, Vh, fv, x, list(I), Efun, eps, shifts)
                        assert d <= max(Vh) - Vh[x]
                        faces += 1
    print("F1 Lemma (1): 40 random (f, Uhat, Vhat, eps) on 4 bits, %d faces (x, I, E) x 16 shifts: bins, tests H_i, alternating identity, monotone components, mean number of cuts = d/h within 1/16" % faces)

def F2F3():
    # blocks of sizes (2,2), (1,3), (2,1,1) on 4 bits
    cnt2 = cnt3 = 0
    M = 8
    shifts = [Fr(2 * j + 1, 2 * M) for j in range(M)]
    for blocks in ([[0, 1], [2, 3]], [[0], [1, 2, 3]], [[0, 1], [2], [3]]):
        for trial in range(25):
            fs = []
            for B in blocks:
                # random nonconstant monotone function of the block variables
                while True:
                    g = random.choice(NONCONST)
                    dep_ok = True
                    vals = {}
                    for x in range(N):
                        key = tuple((x >> i) & 1 for i in B)
                        v = (g >> x) & 1
                        if vals.setdefault(key, v) != v: dep_ok = False; break
                    if dep_ok and g != (1 << N) - 1: break
                fs.append(g)
            F = 0
            for g in fs: F |= g
            eps = Fr(1, 16); h = 1 - 4 * eps
            # (2): arbitrary representation of F
            Amass = Fr(random.randint(1, 7), 2)
            Vv = evalc(rand_combo(random.randint(1, 6), Amass))
            p1 = random.choice(MON); p2 = random.choice(MON)
            Uh = [Vv[x] + ((F >> x) & 1) + eps / 2 * ((p1 >> x) & 1) for x in range(N)]
            Vh = [Vv[x] + eps / 2 * ((p2 >> x) & 1) for x in range(N)]
            fv = [(F >> x) & 1 for x in range(N)]
            x = 0; tot = Fr(0)
            order = list(range(len(blocks))); random.shuffle(order)
            for bi in order:
                B = blocks[bi]
                ys = [sum(1 << i for j, i in enumerate(B) if (s >> j) & 1) for s in range(1 << len(B))]
                for y in ys:
                    assert fv[x | y] == (fs[bi] >> y) & 1     # local restriction is exactly f_i
                d = lemma1(Uh, Vh, fv, x, B, lambda y: 0, eps, shifts)
                best = max((y for y in ys if not fv[x | y]), key=lambda y: Vh[x | y])
                assert Vh[x | best] - Vh[x] == d
                x |= best; tot += d
                assert not fv[x]
            assert tot == Vh[x] - Vh[0] <= max(Vh)
            cnt2 += 1
            # (3): thresholds of the count
            reps = []; A = Fr(0)
            Vc = [Fr(0)] * N
            for g in fs:
                a = Fr(random.randint(0, 4), 2); A += a
                if a:
                    vv = evalc(rand_combo(random.randint(1, 4), a))
                    Vc = [Vc[x] + vv[x] for x in range(N)]
            count = [sum((g >> x) & 1 for g in fs) for x in range(N)]
            Uc = [Vc[x] + count[x] + eps / 2 * ((p1 >> x) & 1) for x in range(N)]
            Vc = [Vc[x] + eps / 2 * ((p2 >> x) & 1) for x in range(N)]
            d = max(Vc) - Vc[0]
            for k in range(1, len(fs) + 1):
                Fk = [1 if count[x] >= k else 0 for x in range(N)]
                csum = Fr(0)
                for sa in shifts:
                    a = sa * h
                    c = int((d + a) // h)
                    cut = lambda i, x: 1 if (i == 0 or (i <= c and Vc[x] - Vc[0] >= i * h - a)) else 0
                    for x in range(N):
                        s = 0
                        for i in range(c + 1):
                            Hi = 1 if Uc[x] - Vc[0] >= i * h - a + k - 2 * eps else 0
                            if cut(i, x) and not cut(i + 1, x):
                                assert Hi == Fk[x]
                            s += 1 if (cut(i + 1, x) or (cut(i, x) and Hi)) else 0
                        s -= sum(cut(i, x) for i in range(1, c + 1))
                        assert s == Fk[x]
                    csum += c
                assert csum / len(shifts) <= d / h + Fr(1, len(shifts))
                assert d <= A + eps / 2
                cnt3 += 1
    print("F2 path argument of (2): %d random direct sums (blocks 2+2, 1+3, 2+1+1): local restriction = f_i, maximizer stays negative, sum of d_i = Vhat(end) - Vhat(0) <= max Vhat" % cnt2)
    print("F3 threshold representation of (3): %d (direct sum, k) pairs x 8 shifts: tests agree on every bin, identity exact, mean number of cuts <= d/h + 1/8, d <= A + eps/2 (the eps/2 comes from the perturbation used by this test; in the note Vhat <= A exactly)" % cnt3)

def dual(g):
    r = 0
    for x in range(N):
        if not (g >> ((N - 1) ^ x)) & 1:
            r |= 1 << x
    return r

def F4():
    for trial in range(200):
        f = random.choice([g for g in NONCONST if g != (1 << N) - 1])
        V = rand_combo(random.randint(1, 6), Fr(random.randint(1, 9), 3))
        U = V + [(Fr(1), f)]
        fd = dual(f)
        for x in range(N):
            s = sum((w for w, g in U if (dual(g) >> x) & 1), Fr(0)) - sum((w for w, g in V if (dual(g) >> x) & 1), Fr(0))
            assert s == (fd >> x) & 1
        for w, g in U:
            gd = dual(g)
            assert gd == 0 or gd in MONSET
            assert (gd == 0) == (g == (1 << N) - 1)
    print("F4 duality: 200 random representations, sum c_g g^d = f^d pointwise; g^d monotone; g^d = 0 exactly for g = 1")

MONSET = set(MON)

# ---------------- Section 4 ----------------
def F5():
    def has_clique(k):
        def f(m, adj):
            for S in itertools.combinations(range(m), k):
                if all((adj[u] >> v) & 1 for u, v in itertools.combinations(S, 2)):
                    return 1
            return 0
        return f
    def connected(m, adj):
        seen = 1; stack = [0]
        while stack:
            u = stack.pop()
            new = adj[u] & ~seen
            while new:
                v = (new & -new).bit_length() - 1
                new &= new - 1
                seen |= 1 << v; stack.append(v)
        return 1 if seen == (1 << m) - 1 else 0
    def no_isolated(m, adj):
        return 1 if all(adj[u] for u in range(m)) else 0
    def maxdeg3(m, adj):
        return 1 if any(bin(a).count("1") >= 3 for a in adj) else 0
    props = [("triangle", has_clique(3)), ("K4", has_clique(4)), ("connected", connected), ("no isolated vertex", no_isolated), ("max degree >= 3", maxdeg3)]
    def adj_of(m, edges):
        adj = [0] * m
        for u, v in edges:
            adj[u] |= 1 << v; adj[v] |= 1 << u
        return adj
    m = 7
    pairs = list(itertools.combinations(range(m), 2))
    def multipartite(classes):
        cl = {}
        for ci, C in enumerate(classes):
            for v in C: cl[v] = ci
        return [(u, v) for u, v in pairs if cl[u] != cl[v]]
    backgrounds = [
        ("empty, p = 1", [list(range(7))], []),
        ("K_{3,4}, p = 2", [[0, 1, 2], [3, 4, 5, 6]], multipartite([[0, 1, 2], [3, 4, 5, 6]])),
        ("K_3 + 4 isolated, p = 2", [[0, 1, 2], [3, 4, 5, 6]], [(0, 1), (0, 2), (1, 2)]),
        ("K_{2,2,3}, p = 3", [[0, 1], [2, 3], [4, 5, 6]], multipartite([[0, 1], [2, 3], [4, 5, 6]])),
        ("K_2 + K_{1,4} on classes {0,1},{2},{3..6}, p = 3", [[0, 1], [2], [3, 4, 5, 6]], [(0, 1)] + [(2, v) for v in (3, 4, 5, 6)]),
    ]
    total = 0; lines = []
    for bname, classes, e0 in backgrounds:
        # hypothesis: independent permutations inside the classes are automorphisms (check on generators)
        E0 = set(frozenset(e) for e in e0)
        for C in classes:
            for i in range(len(C) - 1):
                tr = {v: v for v in range(m)}; tr[C[i]], tr[C[i + 1]] = C[i + 1], C[i]
                assert set(frozenset((tr[u], tr[v])) for u, v in e0) == E0
        for D in (1, 2, 3):
            reps = [C[:min(len(C), 2 * D)] for C in classes]
            # family of maps covering all vertex subsets of size <= 2D
            subsets = [S for r in range(1, 2 * D + 1) for S in itertools.combinations(range(m), r)]
            uncovered = set(subsets); fam = []
            while uncovered:
                phi = {}
                for C, R in zip(classes, reps):
                    for v in C: phi[v] = random.choice(R)
                cov = [S for S in uncovered if len(set(phi[v] for v in S)) == len(S)]
                if cov:
                    fam.append(phi); uncovered.difference_update(cov)
            for pname, f in props:
                if f(m, adj_of(m, e0)): continue      # g would be constant 1; nothing to test at y = 0
                memoH = {}
                def Hval(zedges):
                    key = frozenset(zedges)
                    if key not in memoH:
                        memoH[key] = 1 if (len(key) > D or f(m, adj_of(m, e0 + [tuple(e) for e in key]))) else 0
                    return memoH[key]
                ny = 0
                for r in range(0, D + 2):
                    for y in itertools.combinations(pairs, r):
                        gval = 1 if (r > D or f(m, adj_of(m, e0 + list(y)))) else 0
                        active = set(v for e in y for v in e)
                        conj = 1
                        for phi in fam:
                            coll = any(phi[u] == phi[v] for u, v in itertools.combinations(sorted(active), 2))
                            if coll: continue
                            z = set(frozenset((phi[u], phi[v])) for u, v in y if phi[u] != phi[v])
                            if not coll: assert len(z) == len(y)
                            if not Hval(z): conj = 0; break
                        val = 1 if (r > D or conj) else 0
                        assert val == gval, (bname, pname, D, y)
                        ny += 1
                total += ny
            lines.append("%s D=%d: %d maps" % (bname, D, len(fam)))
    # with a wrong (non-automorphic) partition the formula must fail somewhere: positive control
    classes = [list(range(7))]; e0 = [(0, 1), (1, 2)]        # a path is not symmetric under S_7
    D = 1; f = has_clique(3)
    bad = 0
    for trial in range(200):
        phi = {v: random.choice([0, 1]) for v in range(7)}
        for y in pairs:
            u, v = y
            if phi[u] == phi[v]: continue
            z = (phi[u], phi[v])
            g = f(m, adj_of(m, e0 + [y])); hz = f(m, adj_of(m, e0 + [z]))
            if g != hz: bad += 1
    assert bad > 0
    # injectivity probability
    for q in range(1, 13):
        for a in range(1, q + 1):
            p = Fr(math.perm(q, a), q ** a)
            assert p >= Fr(math.factorial(a), a ** a) and float(p) >= math.exp(-a)
    print("F5 Section 4 formula = g on all y with |y| <= D + 1 (larger y are accepted by the first disjunct), m = 7, D = 1, 2, 3, 5 backgrounds x up to 5 invariant properties: %d evaluations; families: %s" % (total, "; ".join(lines)))
    print("F5 positive control: with a background that does not satisfy the symmetry hypothesis (path 0-1-2, one class) the compression changes the value (%d mismatches); injectivity probability >= a!/a^a >= e^-a for q <= 12" % bad)

def F6():
    # Section 3 iteration with exact potentials: the increase at each step is the d of Lemma (1) with E = [|y| > D]
    eps = Fr(1, 16)
    runs = 0
    for trial in range(60):
        f = random.choice([g for g in NONCONST if g != (1 << N) - 1])
        Vv = evalc(rand_combo(random.randint(1, 6), Fr(random.randint(1, 7), 2)))
        fv = [(f >> x) & 1 for x in range(N)]
        Uh = [Vv[x] + fv[x] for x in range(N)]
        x = 0; D = 1; tot = Fr(0); steps = 0
        while True:
            zeros = [i for i in range(n) if not (x >> i) & 1]
            if not zeros: break
            d = lemma1(Uh, Vv, fv, x, zeros, lambda y: weight(y) > D, eps, [Fr(1, 4), Fr(3, 4)])
            cands = [x | (1 << i) for i in zeros if not fv[x | (1 << i)]] + [x]
            best = max(cands, key=lambda z: Vv[z])
            assert Vv[best] - Vv[x] == d
            if d == 0: break
            assert best != x and weight(best) - weight(x) <= D
            x = best; tot += d; steps += 1
        assert tot == Vv[x] - Vv[0]
        runs += 1
    print("F6 Section 3: %d runs of the iteration (4) with D = 1 and I = all zero coordinates: the maximizer is negative, moves at most D bits, strictly moves when d > 0, increases telescope" % runs)

F1(); F2F3(); F4(); F5(); F6()
print("ALL TESTS PASSED")
