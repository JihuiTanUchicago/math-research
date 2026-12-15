#!/usr/bin/env python3
"""Audit pass 1 of proofs/MONOTONE_SPARSE_STRIP_EFFICIENCY_BARRIER_CHATGPT.md (ChatGPT round 16).

Standard library only.  Run: python3 audits/scripts/audit_sparse_strip_efficiency_barrier_pass1.py

T1  Section 1 as an executed construction: the recursion 1b with real guards and real dual-rail formulas
    (minterm form and maxterm form, both monotone in the 2n rails, evaluated on inconsistent rail vectors
    too), evaluated on ALL inputs (colliding or not), then the global correction 1c with a family of maps
    injective on every set of size <= D.  Compared with F_{a,b} on the whole cube.  n = 4: all 168 monotone
    functions, all 0 <= a <= b <= D <= 4.  n = 5: random functions.
T2  Claim of 1b: H_{a,b,J} equals the strip of f_J on every collision-free assignment, for every set of
    active colours of every map used.
T3  Controls (n = 5): OR across colourings is wrong; dropping P_i is wrong; a family without an injective map for
    some support is wrong.
T4  Section 5 of the note: the count 383,040 and zero counterexamples, with the note's own procedure.
T5  Section 2: g_D = sum_I F_I - sum_j [|x| >= j] for every residue, interval lengths <= w, average
    negative mass exactly D/w.  Section 4: g_D = OR_I (F_I AND NOT [|x| >= next start]).
T6  Arithmetic: (D+1)^(2w) <= (n+1)^2 and 1/w <= 2 log(D+2)/log(n+1) for w = w(n, D); family size of 1a;
    NOT count of Section 4 for D = (log n)^p.
"""
import itertools, math, random, sys
from fractions import Fraction as Fr

random.seed(16)

def popc(x):
    return bin(x).count("1")

def monotone_functions(n):
    """all monotone truth tables on n <= 4 variables, as lists"""
    N = 1 << n
    out = []
    for t in range(1 << N):
        ok = True
        for x in range(N):
            if t >> x & 1:
                for i in range(n):
                    if not t >> (x | 1 << i) & 1:
                        ok = False; break
                if not ok:
                    break
        if ok:
            out.append([t >> x & 1 for x in range(N)])
    return out

def random_monotone(n):
    N = 1 << n
    # union of up-sets of a few random points
    gens = [random.randrange(N) for _ in range(random.randrange(0, 5))]
    return [int(any(x & g == g for g in gens)) for x in range(N)]

def dual_rail(val, n, form, pos, neg):
    """AND/OR formula for f in the rails; pos, neg are bitmasks of rails equal to 1.
    form 0: OR over true z of AND(pos_i for i in z, neg_i for i not in z)
    form 1: AND over false z of OR(pos_i for i not in z, neg_i for i in z)"""
    full = (1 << n) - 1
    if form == 0:
        for z in range(1 << n):
            if val[z] and z & pos == z and (full ^ z) & neg == (full ^ z):
                return 1
        return 0
    for z in range(1 << n):
        if not val[z] and not ((full ^ z) & pos or z & neg):
            return 0
    return 1

class Strip:
    """the recursion of 1b for one map h (list of colours)"""
    def __init__(self, val, n, h, form, drop_P=False):
        self.val, self.n, self.h, self.form, self.drop_P = val, n, h, form, drop_P
        self.colors = sorted(set(h))
        self.cls = {j: sum(1 << i for i in range(n) if h[i] == j) for j in self.colors}
        self.memo = {}

    def H(self, a, b, active, x):
        """active: frozenset of colours.  Output with the guards, on any input x (bits outside J ignored)."""
        key = (a, b, active, x)
        if key in self.memo:
            return self.memo[key]
        n = self.n; full = (1 << n) - 1
        J = 0
        for j in active:
            J |= self.cls[j]
        xJ = x & J
        wt = popc(xJ)
        if wt >= b + 1:
            res = 1
        elif wt < a:
            res = 0
        else:
            pos = xJ
            neg = full ^ J              # omitted coordinates are fixed to zero: negative literal 1
            for j in active:
                sub = None
                for i in range(n):
                    if not self.cls[j] >> i & 1:
                        continue
                    if a == b:
                        hi = int(popc(xJ & ~(1 << i)) >= a)
                    else:
                        P = int(xJ & self.cls[j] & ~(1 << i) != 0)
                        if self.drop_P:
                            P = 0
                        if P:
                            hi = 1
                        else:
                            if sub is None:
                                sub = self.H(a, b - 1, active - {j}, x)
                            hi = sub
                    if hi:
                        neg |= 1 << i
            res = dual_rail(self.val, n, self.form, pos, neg)
        self.memo[key] = res
        return res

    def collides(self, x):
        return any(popc(x & c) >= 2 for c in self.cls.values())

    def G(self, a, b, x):
        w = popc(x)
        if w >= b + 1:
            return 1
        if w < a:
            return 0
        return int(self.collides(x) or self.H(a, b, frozenset(self.colors), x))

def target(val, a, b, x):
    w = popc(x)
    return 0 if w < a else (1 if w > b else val[x])

def injective_family(n, D):
    """greedy family of maps [n] -> [q], q = min(n, max(1, D^2)), some map injective on each set of size <= D"""
    q = min(n, max(1, D * D))
    if q == n:
        return [list(range(n))]
    sets = [s for s in range(1 << n) if 1 <= popc(s) <= D]
    fam = []
    while sets:
        h = [random.randrange(q) for _ in range(n)]
        cov = [s for s in sets if len({h[i] for i in range(n) if s >> i & 1}) == popc(s)]
        if cov:
            fam.append(h)
            cs = set(cov)
            sets = [s for s in sets if s not in cs]
    return fam

def t1_t2():
    n = 4; N = 1 << n
    funcs = monotone_functions(n)
    assert len(funcs) == 168
    fams = {D: injective_family(n, D) for D in range(1, n + 1)}
    extra = [[0, 0, 1, 1], [0, 1, 0, 1], [0, 0, 0, 1], [0, 1, 1, 2], [0, 0, 0, 0]]   # further maps for T2
    cases = 0; cf = 0
    for val in funcs:
        for form in (0, 1):
            for D in range(1, n + 1):
                strips = [Strip(val, n, h, form) for h in fams[D]]
                for b in range(0, D + 1):
                    for a in range(0, b + 1):
                        for x in range(N):
                            out = all(s.G(a, b, x) for s in strips)
                            assert out == target(val, a, b, x), (val, form, D, a, b, x)
                        cases += 1
            # T2: all active-colour subsets of some maps, collision-free assignments, all intervals
            for h in extra + fams[2]:
                s = Strip(val, n, h, form)
                for m in range(1, len(s.colors) + 1):
                    for act in itertools.combinations(s.colors, m):
                        act = frozenset(act)
                        J = sum(s.cls[j] for j in act)
                        y = J
                        while True:            # y ranges over subsets of J
                            if not s.collides(y):
                                for b in range(0, n + 1):
                                    for a in range(0, b + 1):
                                        assert s.H(a, b, act, y) == target(val, a, b, y)
                                        cf += 1
                            if y == 0:
                                break
                            y = (y - 1) & J
    print("T1 n = 4: construction 1b + 1c = F_{a,b} on the whole cube, 168 functions x 2 rail forms x all "
          "0 <= a <= b <= D <= 4 (family sizes %s): %d cases OK" % ({D: len(f) for D, f in fams.items()}, cases))
    print("T2 n = 4: H_{a,b,J} = strip of f_J on every collision-free assignment, all active colour sets: "
          "%d checks OK" % cf)
    n = 5; N = 1 << n
    cases = 0
    for _ in range(40):
        val = random_monotone(n)
        form = random.randrange(2)
        D = random.randrange(1, n + 1)
        fam = injective_family(n, D)
        strips = [Strip(val, n, h, form) for h in fam]
        for b in range(0, D + 1):
            for a in range(0, b + 1):
                for x in range(N):
                    assert all(s.G(a, b, x) for s in strips) == target(val, a, b, x)
                cases += 1
    print("T1 n = 5: 40 random (f, rail form, D, family): %d (a, b) cases OK on the whole cube" % cases)

def t3():
    n = 5; N = 1 << n
    funcs = [random_monotone(n) for _ in range(80)]
    bad_or = bad_drop = bad_fam = tot = 0
    D = 2                      # q = 4 < n: genuine hashing
    fam = injective_family(n, D)
    assert len(fam) >= 2
    for val in funcs:
        strips = [Strip(val, n, h, 0) for h in fam]
        dropped = [Strip(val, n, h, 0, drop_P=True) for h in fam]
        single = [Strip(val, n, [0, 0, 1, 2, 3], 0)]
        for b in range(0, D + 1):
            for a in range(0, b + 1):
                tot += 1
                if any(any(s.G(a, b, x) for s in strips) != target(val, a, b, x) for x in range(N)):
                    bad_or += 1
                if any(all(s.G(a, b, x) for s in dropped) != target(val, a, b, x) for x in range(N)):
                    bad_drop += 1
                if any(all(s.G(a, b, x) for s in single) != target(val, a, b, x) for x in range(N)):
                    bad_fam += 1
    assert bad_or > 0 and bad_drop > 0 and bad_fam > 0
    print("T3 controls (n = 5, D = 2, q = 4, family of %d maps, %d (f, a, b) cases): OR across colourings "
          "wrong in %d, P_i dropped wrong in %d, one non-injective map wrong in %d"
          % (len(fam), tot, bad_or, bad_drop, bad_fam))

def partitions(n):
    def rec(i, cur):
        if i == n:
            yield list(cur); return
        for c in range(max(cur, default=-1) + 2):
            cur.append(c); yield from rec(i + 1, cur); cur.pop()
    yield from rec(0, [])

def t4():
    n = 4; N = 1 << n; full = N - 1
    funcs = monotone_functions(n)
    parts = list(partitions(n))
    assert len(parts) == 15
    total = 0
    for val in funcs:
        for h in parts:
            cls = {}
            for i in range(n):
                cls[h[i]] = cls.get(h[i], 0) | 1 << i
            for x in range(N):
                if any(popc(x & c) >= 2 for c in cls.values()):
                    continue
                for b in range(0, n + 1):
                    for a in range(0, b + 1):
                        neg = 0
                        for i in range(n):
                            c = cls[h[i]]
                            if a == b:
                                hi = int(popc(x & ~(1 << i)) >= a)
                            else:
                                hi = int((x & c & ~(1 << i)) != 0) or target(val, a, b - 1, x & ~c)
                            if hi:
                                neg |= 1 << i
                        sim = dual_rail(val, n, 0, x, neg)
                        w = popc(x)
                        out = 1 if w >= b + 1 else (sim if w >= a else 0)
                        assert out == target(val, a, b, x)
                        total += 1
    assert total == 383040, total
    print("T4 Section 5 of the note reproduced: %d cases, zero counterexamples" % total)

def t5():
    n = 6; N = 1 << n
    checks = 0
    for _ in range(60):
        val = random_monotone(n)
        for D in range(1, n + 1):
            gD = [1 if popc(x) > D else val[x] for x in range(N)]
            for w in range(1, D + 2):
                neg_total = 0
                for res in range(w):
                    internal = [j for j in range(1, D + 1) if j % w == res]
                    starts = [0] + internal
                    ends = [s - 1 for s in internal] + [D]
                    assert all(e - s + 1 <= w for s, e in zip(starts, ends))
                    neg_total += len(internal)
                    for x in range(N):
                        wt = popc(x)
                        s1 = sum(target(val, s, e, x) for s, e in zip(starts, ends)) - sum(int(wt >= j) for j in internal)
                        assert s1 == gD[x]
                        # Section 4
                        o = 0
                        for idx, (s, e) in enumerate(zip(starts, ends)):
                            guard = 1 if idx == len(starts) - 1 else int(not wt >= starts[idx + 1])
                            o |= target(val, s, e, x) & guard
                        assert o == gD[x]
                    checks += 1
                assert Fr(neg_total, w) == Fr(D, w)
    print("T5 Sections 2 and 4 (n = 6): signed identity and OR identity for every residue, lengths <= w, "
          "average negative mass = D/w: %d (f, D, w, residue) cases OK" % checks)

def t6():
    worst = 0.0
    for n in range(1, 1500):
        for D in range(1, n + 1):
            x = math.log2(n + 1) / math.log2(D + 2)
            w = max(1, math.floor(x))
            assert (D + 1) ** (2 * w) <= (n + 1) ** 2
            assert (D + 2) ** w <= n + 1 or w == 1
            worst = max(worst, (1.0 / w) / (math.log(D + 2) / math.log(n + 1)))
    assert worst <= 2.0 + 1e-9
    print("T6a w(n, D): (D+1)^(2w) <= (n+1)^2 for all 1 <= D <= n < 1500; "
          "max of (1/w) / (log(D+2)/log(n+1)) = %.4f (<= 2)" % worst)
    # 1a: collision bound and family size
    for n in range(2, 60):
        for D in range(1, n + 1):
            q = min(n, max(1, D * D))
            if q < n:
                assert Fr(D * (D - 1), 2 * q) < Fr(1, 2)
                m = math.floor(D * math.log2(n + 1)) + 1
                nsets = sum(math.comb(n, s) for s in range(D + 1))
                assert nsets <= (n + 1) ** D and nsets < 2 ** m
    print("T6b 1a: collision probability < 1/2 when q = D^2 < n; floor(D log2(n+1)) + 1 maps suffice (n < 60)")
    # Section 4: NOT count for D = (log n)^p, n = 2^m
    for p in (2, 3, 5):
        devs = []
        for e in range(3, 60):
            m = 2 ** e
            D = m ** p
            w = max(1, (m * 10 ** 6) // int(math.log2(D + 2) * 10 ** 6))
            K = -(-(D + 1) // w)
            nots = (K - 1).bit_length()          # ceil(log2 K)
            devs.append(nots - ((p - 1) * e + math.log2(e)))
        print("T6c D = (log n)^%d, n = 2^m, m = 2^3 .. 2^59: ceil(log2 K) - ((p-1) loglog n + logloglog n) "
              "in [%.3f, %.3f]" % (p, min(devs), max(devs)))
        assert max(devs) - min(devs) < 3

if __name__ == "__main__":
    t1_t2(); t3(); t4(); t5(); t6()
    print("ALL TESTS PASSED")
