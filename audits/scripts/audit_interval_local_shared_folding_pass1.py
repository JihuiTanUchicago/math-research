#!/usr/bin/env python3
"""Audit run 239, pass 1: proofs/HARDNESS_MAGNIFICATION_INTERVAL_LOCAL_SHARED_FOLDING_CHATGPT.md (round 39).

Standard library only.
S1 Section 2: gate-level exactly-one flag and one-hot index trees (binary gates counted), exhaustive.
S2 Section 3: the decoder MAIN / BOUNDARY with the three-segment first scan, exhaustive over the cube for
   random interval-local f (random labels), including n not a multiple of K and truncated strips; scan gate
   counts.
S3 Section 4: the counting comparison M versus the number of circuits of size <= 3n (two standard counts).
S4 Section 5: parameters of the compressed language.
S5 Section 6: labels (XOR / NOR restrictions, n^2 + 1 labels), the grid circuit for E1_n with its gate count,
   exhaustive search: no B2 circuit with <= 3 gates computes E1_3, and a circuit with 4 gates exists.
"""
import itertools, math, random

random.seed(2391)


class Ckt:
    """wires are Python ints 0/1 evaluated on the fly; only the number of binary gates is tracked"""

    def __init__(self):
        self.g = 0

    def OR(self, a, b):
        self.g += 1
        return a | b

    def AND(self, a, b):
        self.g += 1
        return a & b

    def ANDN(self, a, b):          # a and not b: one B2 gate
        self.g += 1
        return a & (1 - b)

    def ortree(self, bits):
        if not bits:
            return 0
        x = bits[0]
        for b in bits[1:]:
            x = self.OR(x, b)
        return x


def exactly_one(c, occ):
    """Section 2 (ii): presence / multiplicity tree. Returns (presence, exactly-one flag)."""
    nodes = [(b, 0) for b in occ]
    while len(nodes) > 1:
        nxt = []
        for i in range(0, len(nodes) - 1, 2):
            (p1, m1), (p2, m2) = nodes[i], nodes[i + 1]
            p = c.OR(p1, p2)
            m = c.OR(c.OR(m1, m2), c.AND(p1, p2))
            nxt.append((p, m))
        if len(nodes) % 2:
            nxt.append(nodes[-1])
        nodes = nxt
    p, m = nodes[0]
    return p, c.ANDN(p, m)


def onehot_index(c, occ):
    """Section 2 (iii): pad to a power of two; subtree returns (presence, local index bits, low bit first)."""
    size = 1
    while size < len(occ):
        size *= 2
    leaves = [(b, []) for b in occ] + [(0, [])] * (size - len(occ))
    while len(leaves) > 1:
        nxt = []
        for i in range(0, len(leaves), 2):
            (p1, i1), (p2, i2) = leaves[i], leaves[i + 1]
            low = [c.OR(a, b) for a, b in zip(i1, i2)]
            nxt.append((c.OR(p1, p2), low + [p2]))      # high bit = presence of the right child
        leaves = nxt
    bits = leaves[0][1]
    return sum(b << i for i, b in enumerate(bits))


def S1():
    worst_flag = worst_idx = 0.0
    for b in range(1, 11):
        for x in range(1 << b):
            occ = [(x >> i) & 1 for i in range(b)]
            c = Ckt()
            p, one = exactly_one(c, occ)
            assert p == (1 if x else 0) and one == (1 if bin(x).count("1") == 1 else 0)
            assert c.g <= 4 * (b - 1) + 1
            worst_flag = max(worst_flag, c.g / b)
            c2 = Ckt()
            idx = onehot_index(c2, occ)
            if bin(x).count("1") == 1:
                assert idx == x.bit_length() - 1
            if x == 0:
                assert idx == 0
            worst_idx = max(worst_idx, c2.g / b)
    # index tree cost for larger b (count only)
    big = []
    for b in (64, 100, 1000, 4096):
        c = Ckt()
        onehot_index(c, [0] * b)
        big.append("%d: %.2f b" % (b, c.g / b))
    print("S1 Section 2: b <= 10, all occupancy vectors: exactly-one flag exact with <= 4(b-1)+1 gates; index "
          "exact on one-hot inputs and 0 on the zero input; gates/b <= %.2f (flag), %.2f (index); index tree "
          "at larger b: %s" % (worst_flag, worst_idx, ", ".join(big)))


def span_ok(x, k):
    return x != 0 and x.bit_length() - ((x & -x).bit_length() - 1) <= k


def make_f(n, k):
    lab = {}
    f0 = random.randint(0, 1)

    def f(x):
        if x == 0:
            return f0
        if not span_ok(x, k):
            return 0
        if x not in lab:
            lab[x] = random.randint(0, 1)
        return lab[x]
    return f


def local_decode(z, width, k):
    """least nonzero position l of z, span test, payload of k bits from l (zero padded)."""
    if z == 0:
        return None
    l = (z & -z).bit_length() - 1
    if z >> (l + k):
        return None
    return l, (z >> l) & ((1 << k) - 1)


def S2():
    stats = []
    total = 0
    for n, K, k in ((12, 4, 1), (12, 4, 2), (13, 4, 2), (14, 8, 3), (14, 8, 4), (15, 8, 4), (16, 8, 2),
                    (16, 4, 2), (11, 8, 4), (9, 8, 4), (17, 8, 4)):
        assert 2 * k <= K <= n
        b = -(-n // K)
        f = make_f(n, k)
        cuts = [a * K for a in range(1, b)]
        strips = [[q for q in range(c - k + 1, c + k - 1) if 0 <= q < n] for c in cuts]
        flat = [q for s in strips for q in s]
        assert len(flat) == len(set(flat))                 # pairwise disjoint (K >= 2k)
        instrip = set(flat)
        vB = len(flat)
        assert vB <= 2 * (k - 1) * (b - 1)
        # gate counts of the scans (structure only, independent of x)
        seg_or = 0
        for a in range(b):
            row = [q for q in range(a * K, min(n, (a + 1) * K))]
            left = [q for q in row if q in instrip and q - a * K < k - 1]
            right = [q for q in row if q in instrip and q not in left]
            core = [q for q in row if q not in instrip]
            assert len(left) <= k - 1 and len(right) <= k - 1
            # contiguity of the three segments
            for seg in (left, core, right):
                assert seg == list(range(seg[0], seg[0] + len(seg))) if seg else True
                seg_or += max(0, len(seg) - 1)
        first_scan = seg_or + 2 * b + b            # combine <= 2 per row, global core flag <= b
        fold = n - K if n >= K else 0
        fold_b = max(0, vB - 2 * (k - 1))
        assert seg_or <= n and fold <= n
        both = only_b = only_m = 0
        for x in range(1 << n):
            rows = [(x >> (a * K)) & ((1 << K) - 1) for a in range(b)]
            nonempty = [a for a in range(b) if rows[a]]
            # MAIN
            main = None
            if len(nonempty) == 1:
                z = 0
                for r_ in rows:
                    z |= r_
                d = local_decode(z, K, k)
                if d:
                    main = (nonempty[0] * K + d[0], d[1])
            # BOUNDARY
            bnd = None
            core_flag = any((x >> q) & 1 for q in range(n) if q not in instrip)
            act = [i for i, s in enumerate(strips) if any((x >> q) & 1 for q in s)]
            if len(act) == 1 and not core_flag and k > 1:
                zz = 0
                for i, s in enumerate(strips):             # column fold over the strips (padded)
                    base = cuts[i] - k + 1
                    for q in s:
                        zz |= ((x >> q) & 1) << (q - base)
                d = local_decode(zz, 2 * (k - 1), k)
                if d:
                    bnd = (cuts[act[0]] - k + 1 + d[0], d[1])
            # claims of the proof
            for cand in (main, bnd):
                if cand:
                    j, p = cand
                    assert (p << j) == x and p & 1 and j == (x & -x).bit_length() - 1
            if main and bnd:
                assert main == bnd
                both += 1
            elif main:
                only_m += 1
            elif bnd:
                only_b += 1
            if span_ok(x, k):
                assert main or bnd
            else:
                assert not main and not bnd
            sel = main or bnd
            out = f(sel[1] << sel[0]) if sel else (f(0) if x == 0 else 0)   # H_n evaluated once
            assert out == f(x)
            total += 1
        stats.append("n=%d K=%d k=%d: first scan %d, fold %d, strip fold %d (v_B=%d); valid MAIN only %d, "
                     "BOUNDARY only %d, both %d" % (n, K, k, first_scan, fold, fold_b, vB, only_m, only_b, both))
    print("S2 Section 3: decoder = f on the whole cube for %d inputs in 11 configurations; every valid "
          "candidate reproduces x with its leftmost one; inputs of span <= k have a valid candidate, others "
          "none; scans:\n   " % total + "\n   ".join(stats))


def S3():
    res = []
    first = None
    for e in range(8, 400):
        n = 2 ** e
        k = math.ceil(math.log2(e)) + 3
        M = (n - k + 1) * 2 ** (k - 1)
        g = 3 * n
        # (a) depth-first code of round 35: 2 bits per slot flag, <= 4 type bits, j+1 references
        dfs = 2 * g + 4 * g + (g + 1) * math.ceil(math.log2(n + g + 2)) + 1
        # (b) classical count (16 (g+n)^2)^g / g!  (log2, Stirling lower bound for g!)
        cls = g * (4 + 2 * math.log2(g + n)) - (g * math.log2(g / math.e)) + 1
        ok = M > dfs
        if ok and first is None:
            first = e
        if not ok:
            first = None
        if e in (16, 24, 32, 64, 128, 256):
            res.append("n=2^%d: M/(n log n)=%.2f, dfs/(n log n)=%.2f, classical/(n log n)=%.2f"
                       % (e, M / (n * e), dfs / (n * e), cls / (n * e)))
    assert first is not None
    print("S3 Section 4: counting comparison for n = 2^e (k = ceil(log e) + 3): M > code length for size 3n "
          "for every e >= %d up to 399; %s" % (first, "; ".join(res)))


def S4():
    for C in (1, 2, 5):
        for n in list(range(1, 3000)) + [2 ** 20 - 1, 2 ** 20, 2 ** 20 + 1]:
            m = n.bit_length()
            assert 2 ** (m - 1) <= n <= 2 ** m - 1
            assert math.ceil(math.log2(n)) <= m if n > 1 else True
            assert C * math.log2(n + 1) <= C * m + 1e-9
    print("S4 Section 5: for m = bit length of n: n in [2^(m-1), 2^m - 1], ceil(log n) <= m, "
          "C log(n+1) <= C m (so H_n is a restriction of H at length (C+2)m)")


def S5():
    # labels
    for n in range(3, 31):
        labels = {0: 0}
        for i in range(n):
            labels[1 << i] = 1
        ntr = 0
        for i, j in itertools.combinations(range(n), 2):
            labels[1 << i | 1 << j] = 0
            a = next(a for a in (0, 1, 2) if a not in (i, j))
            t = 1 << i | 1 << j | 1 << a
            if t not in labels:
                ntr += 1
            labels[t] = 0
        for i, j in itertools.combinations(range(n), 2):
            a = next(a for a in (0, 1, 2) if a not in (i, j))
            r0 = [labels[(u << i) | (v << j)] for u in (0, 1) for v in (0, 1)]
            r1 = [labels[(u << i) | (v << j) | 1 << a] for u in (0, 1) for v in (0, 1)]
            assert r0 == [0, 1, 1, 0] and r1 == [1, 0, 0, 0]          # XOR and NOR
        assert len(labels) <= n * n + 1 and ntr <= math.comb(n, 2)
        assert all(v == (1 if bin(x).count("1") == 1 else 0) for x, v in labels.items())
    # grid circuit
    out = []
    for n in range(2, 17):
        s = math.isqrt(n - 1) + 1
        rowsn = -(-n // s)
        gmax = 0
        for x in range(1 << n):
            c = Ckt()
            bits = [(x >> i) & 1 for i in range(n)]
            ro = [c.ortree(bits[a * s:(a + 1) * s]) for a in range(rowsn)]
            co = [c.ortree(bits[l::s]) for l in range(s)]
            _, r1 = exactly_one(c, ro)
            _, c1 = exactly_one(c, co)
            y = c.AND(r1, c1)
            assert y == (1 if bin(x).count("1") == 1 else 0)
            gmax = max(gmax, c.g)
        out.append((n, gmax))
        assert gmax <= 2 * n + 8 * s + 3
    # exhaustive: E1_3 needs 4 gates
    tt_in = [0b10101010, 0b11001100, 0b11110000]
    target = sum(1 << x for x in range(8) if bin(x).count("1") == 1)
    ops = []
    for code in range(16):
        ops.append(code)

    def apply(code, a, b):
        r = 0
        for x in range(8):
            u, v = (a >> x) & 1, (b >> x) & 1
            if (code >> (2 * u + v)) & 1:
                r |= 1 << x
        return r
    tab = {}

    def ap(code, a, b):
        key = (code, a, b)
        if key not in tab:
            tab[key] = apply(code, a, b)
        return tab[key]
    found = {1: False, 2: False, 3: False}
    ncirc = 0
    for g in (1, 2, 3):
        def rec(vals, depth):
            nonlocal ncirc
            if depth == g:
                ncirc += 1
                return vals[-1] == target
            for i in range(len(vals)):
                for j in range(i, len(vals)):
                    for code in range(16):
                        if rec(vals + [ap(code, vals[i], vals[j])], depth + 1):
                            return True
            return False
        found[g] = rec(list(tt_in), 0)
    assert not any(found.values())
    s_ = tt_in[0] ^ tt_in[1]
    c_ = tt_in[0] & tt_in[1]
    assert ((s_ ^ tt_in[2]) & ~c_) & 0xFF == target         # 4 gates: XOR, AND, XOR, AND-NOT
    print("S5 Section 6: labels for n = 3..30: XOR on every pair with the rest zero, NOR with the anchor set, "
          "at most n^2 + 1 labels, all consistent with E1_n; grid circuit exact for n = 2..16 (all inputs), "
          "gates (n, max): %s; E1_3: no circuit with <= 3 gates among %d enumerated (all 16 gate types, any "
          "fan-out), and ((x1 xor x2) xor x3) and not (x1 and x2) has 4 = 2n - 2 gates"
          % (" ".join("%d:%d" % t for t in out), ncirc))


S1()
S2()
S3()
S4()
S5()
print("ALL TESTS PASSED")
