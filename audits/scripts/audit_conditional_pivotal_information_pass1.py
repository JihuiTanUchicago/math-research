#!/usr/bin/env python3
"""Audit pass 1 of proofs/MONOTONE_HYPERPLANE_CONDITIONAL_PIVOTAL_INFORMATION_CHATGPT.md (ChatGPT round 27).
Standard library only. Everything is exact enumeration of the auxiliary law R at fixed p
(Fractions for the identities, floats for logarithms). Run: python3 <this file>   (about 20 s)."""
import random, itertools, math
from fractions import Fraction as Fr
from collections import defaultdict

rnd = random.Random(27)
LAM = math.log(5 / 4)
M0 = (2 / 3) * (5 / 4) + (1 / 3) * (4 / 5) ** 4

def rank(vs):
    vs = list(vs); r = 0
    while vs:
        v = vs.pop()
        if v:
            r += 1; low = v & -v
            vs = [w ^ v if w & low else w for w in vs]
    return r

def par(x): return bin(x).count("1") & 1
def wt(x): return bin(x).count("1")

def max_t(cols):
    t = 0
    for s in range(1, len(cols) + 1):
        if all(rank(c) == s for c in itertools.combinations(cols, s)): t = s
        else: break
    return t

def rand_monotone(r):
    g = [0] * (1 << r)
    for _ in range(rnd.randint(1, 4)):
        m = 0
        for i in rnd.sample(range(r), rnd.randint(1, min(r, 5))): m |= 1 << i
        for x in range(1 << r):
            if x & m == m: g[x] = 1
    return g

def law_R(cols, k, p):
    """list of (u, Umask, X, weight) under R at fixed p"""
    r = len(cols); out = []
    for u in range(1 << k):
        U = sum(1 << i for i in range(r) if par(u & cols[i]))
        H = [i for i in range(r) if not U >> i & 1]
        for sub in range(1 << len(H)):
            X = sum(1 << H[j] for j in range(len(H)) if sub >> j & 1)
            w = Fr(1, 1 << k) * p ** wt(X) * (1 - p) ** (len(H) - wt(X))
            out.append((u, U, X, w))
    return out

def S_of(g, X, r):
    if g[X]: return 0
    return sum(1 << i for i in range(r) if not X >> i & 1 and g[X | 1 << i])

def kl(q, q0):
    s = 0.0
    if q > 0: s += q * math.log(q / q0)
    if q < 1: s += (1 - q) * math.log((1 - q) / (1 - q0))
    return s

def cmi(joint):
    """joint: dict (z, a, b) -> prob.  Returns I(A;B|Z) in nats."""
    pz = defaultdict(float); pza = defaultdict(float); pzb = defaultdict(float)
    for (z, a, b), w in joint.items():
        pz[z] += w; pza[z, a] += w; pzb[z, b] += w
    return sum(w * math.log(w * pz[z] / (pza[z, a] * pzb[z, b])) for (z, a, b), w in joint.items() if w > 0)

ODD = [x for x in range(16) if par(x)]          # 8 columns in F_2^4, every 3 independent
assert max_t(ODD) == 3

def matrices():
    yield ODD, 4
    for _ in range(5):
        k = 3; r = 7
        while True:
            cols = [rnd.randrange(1, 8) for _ in range(r)]
            if rank(cols) == k: break
        yield cols, k

# ---------------- T1: Section 1 ----------------
def T1():
    n = 0; maxB = Fr(0)
    for cols, k in matrices():
        r = len(cols)
        for _ in range(4):
            g = rand_monotone(r)
            for p in (Fr(1, 4), Fr(1, 3), Fr(1, 2)):
                A = B = Fr(0); dF = Fr(0)
                for u, U, X, w in law_R(cols, k, p):
                    S = S_of(g, X, r)
                    A += w * wt(S & U); B += w * wt(S & ~U)
                # d0 by direct enumeration of Q0 at this p
                d0 = Fr(0)
                for e in range(r):
                    us = [u for u in range(1 << k) if par(u & cols[e])]
                    for u in us:
                        U = sum(1 << i for i in range(r) if par(u & cols[i]))
                        H = [i for i in range(r) if not U >> i & 1]
                        for sub in range(1 << len(H)):
                            X = sum(1 << H[j] for j in range(len(H)) if sub >> j & 1)
                            w = Fr(1, r * len(us)) * p ** wt(X) * (1 - p) ** (len(H) - wt(X))
                            d0 += w * (g[X | 1 << e] - g[X])
                assert d0 == 2 * A / r, "identity (1)"
                # (1-p) F_u'(p), derivative of the polynomial F_u computed from weight counts
                Bp = Fr(0)
                for u in range(1 << k):
                    U = sum(1 << i for i in range(r) if par(u & cols[i]))
                    H = [i for i in range(r) if not U >> i & 1]; h = len(H)
                    c = [0] * (h + 1)
                    for sub in range(1 << h):
                        X = sum(1 << H[j] for j in range(h) if sub >> j & 1)
                        c[wt(X)] += g[X]
                    d = Fr(0)
                    for j in range(h + 1):
                        if c[j]:
                            t1 = j * p ** (j - 1) * (1 - p) ** (h - j) if j else 0
                            t2 = (h - j) * p ** j * (1 - p) ** (h - j - 1) if h - j else 0
                            d += c[j] * (t1 - t2)
                    Bp += Fr(1, 1 << k) * (1 - p) * d
                assert Bp == B, "derivative identity"
                n += 1
            # integrated B by Simpson on [1/4,1/2] with density 4 (float), must be <= 3 <= 4
            def Bf(p):
                return float(sum(w * wt(S_of(g, X, r) & ~U) for u, U, X, w in law_R(cols, k, p)))
            N = 8; hh = Fr(1, 4) / N
            s = Bf(Fr(1, 4)) + Bf(Fr(1, 2)) + sum((4 if j % 2 else 2) * Bf(Fr(1, 4) + j * hh) for j in range(1, N))
            Bint = 4 * float(hh) / 3 * s
            assert Bint <= 3 + 1e-6; maxB = max(maxB, Bint)
    print("T1 d0 = 2A/r exactly at fixed p (direct Q0 enumeration) and E[sum (1-U_i) D_i] = E_u (1-p) F_u'(p) exactly: %d (matrix, g, p) cases OK; integrated B <= 3 in all (max %.4f)" % (n, maxB))

# ---------------- T2: Section 2 ----------------
def blocks_for(cols, t):
    r = len(cols); idx = list(range(r)); rnd.shuffle(idx); bl = []
    while idx:
        s = rnd.randint(1, t); bl.append(idx[:s]); idx = idx[s:]
    return bl

def T2():
    n = 0; worst7 = -1e9; nz = 0
    for cols, k in matrices():
        r = len(cols); t = max_t(cols)
        for _ in range(4):
            g = rand_monotone(r); bl = blocks_for(cols, t)
            for p in (Fr(1, 4), Fr(1, 3), Fr(1, 2)):
                L = law_R(cols, k, p); q0 = 1 / (2 - float(p))
                A = B = 0.0; K = 0.0; Itot = 0.0
                for u, U, X, w in L:
                    S = S_of(g, X, r); A += float(w) * wt(S & U); B += float(w) * wt(S & ~U)
                for V in bl:
                    Vm = sum(1 << i for i in V)
                    # posterior product law of U_V given X_V (exact)
                    pz = defaultdict(Fr); pzu = defaultdict(Fr)
                    for u, U, X, w in L:
                        pz[X & Vm] += w; pzu[X & Vm, U & Vm] += w
                    for (z, uv), w in pzu.items():
                        pred = Fr(1)
                        for i in V:
                            if z >> i & 1: pred *= 0 if uv >> i & 1 else 1
                            else: pred *= 1 / (2 - p) if uv >> i & 1 else 1 - 1 / (2 - p)
                        assert w == pz[z] * pred, "posterior product law"
                    KV = 0.0
                    for i in V:
                        a = defaultdict(float); a1 = defaultdict(float)
                        for u, U, X, w in L:
                            if S_of(g, X, r) >> i & 1:
                                a[X & Vm] += float(w); a1[X & Vm] += float(w) * (U >> i & 1)
                        for z, al in a.items():
                            assert not z >> i & 1
                            KV += al * kl(a1[z] / al, q0)       # = pz * alpha * KL
                    joint = defaultdict(float)
                    for u, U, X, w in L:
                        joint[X & Vm, S_of(g, X, r) & Vm, U & Vm] += float(w)
                    IV = cmi(joint)
                    assert KV <= IV + 1e-12, "(6) blockwise"
                    K += KV; Itot += IV
                lhs = LAM * (A - 4 * B); rhs = K + math.log(M0) * (A + B)
                assert lhs <= rhs + 1e-12, "(7)"
                assert K <= math.log(3) * (A + B) + 1e-12, "(5) pointwise in p"
                worst7 = max(worst7, lhs - rhs); nz += K > 1e-9; n += 1
    print("T2 posterior product law with q0 = 1/(2-p) exactly; (7) lambda(A-4B) <= K + ln(m0)(A+B), K <= ln 3 (A+B), K_V <= I(S_V;U_V|X_V,p) at fixed p: %d (matrix, g, partition, p) cases OK (K > 0 in %d; max lhs-rhs of (7) = %.4f); m0 = %.5f" % (n, nz, worst7, M0))

# ---------------- T3: Section 3 ----------------
def T3():
    cols, k = ODD, 4; r = 8; t = 3; p = Fr(1, 3)
    L = law_R(cols, k, p)
    # (a) adaptive trees with <= T distinct outside queries: transcript independent of U_V given X_V
    na = 0; fail_ctrl = 0
    for trial in range(300):
        V = rnd.sample(range(r), rnd.randint(1, 2)); Vm = sum(1 << i for i in V); T = t - len(V)
        out = [i for i in range(r) if i not in V]
        for depth, control in ((T, False), (T + 1, True)):
            tree = {}
            def run(X):
                hist = (X & Vm,)
                for _ in range(depth):
                    key = hist
                    if key not in tree:
                        asked = set(hist[1::2])
                        cand = [j for j in out if j not in asked]
                        tree[key] = rnd.choice(cand + [None]) if not control else rnd.choice(cand)
                    j = tree[key]
                    if j is None: break
                    hist = hist + (j, X >> j & 1)
                return hist
            joint = defaultdict(Fr); pz = defaultdict(Fr); pa = defaultdict(Fr); pb = defaultdict(Fr)
            for u, U, X, w in L:
                z = X & Vm; a = run(X); b = U & Vm
                joint[z, a, b] += w; pz[z] += w; pa[z, a] += w; pb[z, b] += w
            ok = all(w * pz[z] == pa[z, a] * pb[z, b] for (z, a, b), w in joint.items())
            # also pairs of probability zero must have zero product
            ok = ok and all((z, a, b) in joint or pa[z, a] * pb[z, b] == 0
                            for (z, a) in pa for (z2, b) in pb if z2 == z)
            if control: fail_ctrl += not ok
            else:
                assert ok, "zero information of the first T answers"; na += 1
    # (b) inequality (8) for exact algorithms: query outside coordinates in an order depending on X_V
    #     until S_V is determined on the support
    nb = 0; pos = 0; tight = 0.0
    for trial in range(120):
        g = rand_monotone(r)
        V = rnd.sample(range(r), rnd.randint(1, 2)); Vm = sum(1 << i for i in V); T = t - len(V)
        out = [i for i in range(r) if i not in V]
        order = {}
        groups = defaultdict(list)
        for u, U, X, w in L: groups[X & Vm].append((U, X, w))
        EL = 0.0; joint = defaultdict(float)
        for z, grp in groups.items():
            o = out[:]; rnd.shuffle(o)
            for U, X, w in grp:
                cons = grp; Lq = 0
                while len({S_of(g, X2, r) & Vm for _, X2, _ in cons}) > 1:
                    j = o[Lq]; Lq += 1
                    cons = [c for c in cons if (c[1] >> j & 1) == (X >> j & 1)]
                EL += float(w) * max(0, Lq - T)
                joint[z, S_of(g, X, r) & Vm, U & Vm] += float(w)
        I = cmi(joint)
        assert I <= math.log(2) * EL + 1e-12, "(8)"
        nb += 1; pos += I > 1e-9
        if EL > 0: tight = max(tight, I / (math.log(2) * EL))
    print("T3 (odd-weight columns in F_2^4, r = 8, t = 3, p = 1/3): transcript of <= T = t-|V| adaptive outside queries independent of U_V given X_V exactly in %d trees; with T+1 queries independence fails in %d of 300 (control); (8) for %d exact stopping algorithms (I > 0 in %d, max I / (ln 2 E(L-T)_+) = %.3f)" % (na, fail_ctrl, nb, pos, tight))
    assert fail_ctrl > 0

# ---------------- T4: Section 4 ----------------
def T4():
    n = 0; worst = -1e9
    for cols, k in matrices():
        r = len(cols); t = max_t(cols)
        for _ in range(6):
            g = rand_monotone(r); bl = blocks_for(cols, t); p = rnd.choice((Fr(1, 4), Fr(1, 3), Fr(1, 2)))
            L = law_R(cols, k, p)
            mode = rnd.choice(("noise", "leaky", "other_g"))
            g2 = rand_monotone(r)
            def shat(u, U, X):
                S = S_of(g, X, r); absent = ~X & ((1 << r) - 1)
                if mode == "noise":   # deterministic pseudo-random edits depending on X only
                    return (S ^ (hash((X, 1)) & hash((X, 2)))) & absent
                if mode == "leaky":   # uses the hidden mask: outside coordinates only
                    return (S | (U & hash((X, 3)))) & absent
                return S_of(g2, X, r)
            A = B = 0.0; edit = 0.0; Ihat = 0.0; Khat = 0.0
            for u, U, X, w in L:
                S = S_of(g, X, r); A += float(w) * wt(S & U); B += float(w) * wt(S & ~U)
                edit += float(w) * wt(S ^ shat(u, U, X))
            q0 = 1 / (2 - float(p))
            for V in bl:
                Vm = sum(1 << i for i in V); joint = defaultdict(float)
                for u, U, X, w in L: joint[X & Vm, shat(u, U, X) & Vm, U & Vm] += float(w)
                Ihat += cmi(joint)
                for i in V:
                    a = defaultdict(float); a1 = defaultdict(float)
                    for u, U, X, w in L:
                        if shat(u, U, X) >> i & 1:
                            a[X & Vm] += float(w); a1[X & Vm] += float(w) * (U >> i & 1)
                    Khat += sum(al * kl(a1[z] / al, q0) for z, al in a.items())
            assert Khat <= Ihat + 1e-12
            assert A - 4 * B <= Khat / LAM + 4 * edit + 1e-12, "(10) with K_hat, pointwise in p"
            worst = max(worst, A - 4 * B - Khat / LAM - 4 * edit); n += 1
    print("T4 A - 4B <= K_hat/lambda + 4 E_edit and K_hat <= I_hat for arbitrary Shat (noisy, mask-leaking, pivotal set of another function): %d cases OK (max slack side %.4f)" % (n, worst))

# ---------------- T5: Section 5 ----------------
def T5():
    # derived property: weights in [3r/8,5r/8] imply |H_u cap O_v| >= r/16 (arithmetic), numeric constants
    assert Fr(3, 8) - Fr(5, 8) + Fr(3, 8) == Fr(1, 8)          # so |H_u cap O_v| >= (r/8)/2
    assert math.log(4 / 3) / 32 > 1 / 128 > math.log(2) / 1000
    # decoder logic on the odd-weight matrix and random ones: exact error probability and entropy formula
    res = []
    for cols, k in list(matrices())[:3]:
        r = len(cols); p = Fr(1, 2); V = [0]; Vm = 1
        L = law_R(cols, k, p); err = Fr(0); cond_ok = 0
        for u, U, X, w in L:
            sel = [cols[i] for i in range(r) if X >> i & 1 and i not in V]
            rk = rank(sel)
            good = all(any(par(v & c) for c in sel) for v in range(1, 1 << k) if v != u)
            if good:
                ann = [v for v in range(1, 1 << k) if all(not par(v & c) for c in sel)]
                assert (rk == k and u == 0 and ann == []) or (rk == k - 1 and ann == [u]), "decoder logic"
                cond_ok += 1
            else: err += w
        # entropy formula H(U_V|X_V,p) = m (1-p/2) h2(1/(2-p)) for |V| = 1 (and by product law for larger V)
        joint = defaultdict(float)
        for u, U, X, w in L: joint[X & Vm, U & Vm] += float(w)
        pz = defaultdict(float)
        for (z, b), w in joint.items(): pz[z] += w
        Hc = -sum(w * math.log(w / pz[z]) for (z, b), w in joint.items() if w > 0)
        q = 1 / (2 - float(p)); h2 = -q * math.log(q) - (1 - q) * math.log(1 - q)
        assert abs(Hc - (1 - float(p) / 2) * h2) < 1e-12
        res.append((cond_ok, float(err)))
    # AND of all inputs: S empty unless |X| = r-1
    r = 8; g = [0] * 255 + [1]
    assert all(S_of(g, X, r) == 0 for X in range(256) if wt(X) != r - 1)
    print("T5 decoder: whenever every v outside {0,u} has a selected outside column with v.M_i = 1, the rank is k (u = 0) or k-1 with unique nonzero annihilator u: OK on", [c for c, _ in res], "samples (toy failure probabilities", ["%.3f" % e for _, e in res], "- tiny r, not exponentially small); H(U_i|X_i,p) = (1-p/2) h2(1/(2-p)); constants (3/4)^(r/32) <= exp(-r/128), 2^k exp(-r/128) -> 0 for k <= r/1000: OK")

# ---------------- T6: Section 6 ----------------
def T6():
    n = 0
    for _ in range(300):
        r = 6; gates = [("in", i) for i in range(r)]
        for _ in range(rnd.randint(3, 12)):
            a, b = rnd.randrange(len(gates)), rnd.randrange(len(gates))
            gates.append((rnd.choice(("and", "or")), a, b))
        full = (1 << r) - 1
        def ev(X):
            v = []
            for gt in gates:
                v.append(X >> gt[1] & 1 if gt[0] == "in" else (v[gt[1]] & v[gt[2]] if gt[0] == "and" else v[gt[1]] | v[gt[2]]))
            return v
        for X in range(1 << r):
            Ts = []
            for gt in gates:
                if gt[0] == "in": Ts.append(full if X >> gt[1] & 1 else 1 << gt[1])
                elif gt[0] == "and": Ts.append(Ts[gt[1]] & Ts[gt[2]])
                else: Ts.append(Ts[gt[1]] | Ts[gt[2]])
            vals = [ev(X | 1 << i) for i in range(r)]
            for j in range(len(gates)):
                assert Ts[j] == sum(1 << i for i in range(r) if vals[i][j])
            gX = ev(X)[-1]
            S = 0 if gX else sum(1 << i for i in range(r) if not X >> i & 1 and vals[i][-1])
            assert S == (0 if gX else Ts[-1]); n += 1
    print("T6 T_v recursion (intersection at AND, union at OR, [r] or {i} at inputs) and S = T_out if g(X) = 0 else empty: %d (DAG with fan-out, X) cases OK" % n)

T1(); T2(); T3(); T4(); T5(); T6()
print("ALL TESTS PASSED")
