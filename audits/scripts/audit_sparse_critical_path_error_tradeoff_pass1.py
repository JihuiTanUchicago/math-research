#!/usr/bin/env python3
"""Second AI audit, run 237: proofs/HARDNESS_MAGNIFICATION_SPARSE_CRITICAL_PATH_ERROR_TRADEOFF_CHATGPT.md
(ChatGPT round 38).  Standard library only.
Run: python3 audits/scripts/audit_sparse_critical_path_error_tradeoff_pass1.py

S2  completion of the partial obstruction: parity / AND selected by a majority, radius 1 and general R,
    with the threshold recurrence at gate level
S3a no gate G and unary maps give XOR under one restriction and AND under another
S3b random B2 circuits on n = 5, 6 inputs accepting all positives and rejecting zero: g >= 2n - 2 - u - v
S3c structural lemma (meeting critical paths give one affine type) on random circuits
S4  exact false-acceptance probabilities of the matching circuits (all perfect matchings, exact hashing
    probabilities), even and odd n, with and without the parity bit; formulas for Pr[|y| = 0], Pr[|y| = 1]
S5  gate-level build of the Section 4 / 5 circuit: agreement with the semantic description, gate count
"""
import itertools, random
from fractions import Fraction

rnd = random.Random(2371)


def wt(x):
    return bin(x).count("1")


# ---------------------------------------------------------------- S2
def S2():
    for n in range(6, 14):
        full = (1 << n) - 1
        for x in range(1 << n):
            w = wt(x)
            H = 1 if wt(x & 0b11111) >= 3 else 0
            out = (1 if w == n else 0) if H else (w & 1)
            if w <= 2:
                assert out == (1 if w == 1 else 0)
            if w >= n - 2:
                assert out == (1 if w == n else 0)
    # general R with the recurrence T_{i,j} = T_{i-1,j} OR (x_i AND T_{i-1,j-1}); gate count
    rows = []
    for n, R in [(7, 3), (9, 2), (10, 4), (12, 3), (13, 6)]:
        assert 2 * R + 1 <= n
        m = 2 * R + 1
        gates = 0
        ok = True
        for x in range(1 << n):
            bits = [(x >> i) & 1 for i in range(m)]
            # T[j] = [at least j ones among the first i bits], j = 0..R+1
            T = [1] + [0] * (R + 1)
            g = 0
            for i in range(m):
                new = T[:]
                for j in range(1, R + 2):
                    new[j] = T[j] | (bits[i] & T[j - 1])
                    g += 2
                T = new
            gates = g
            H = T[R + 1]
            w = wt(x)
            out = (1 if w == n else 0) if H else (w & 1)
            if w <= R:
                ok &= (H == 0 and out == (w & 1))
            if w >= n - R:
                ok &= (H == 1 and out == (1 if w == n else 0))
        assert ok
        rows.append("n=%d R=%d selector gates <= %d" % (n, R, gates))
    print("S2 completion correct on both balls for n = 6..13 (R = 1 labels of O_n) and:", "; ".join(rows))


# ---------------------------------------------------------------- S3a
def S3a():
    un = [lambda t: 0, lambda t: 1, lambda t: t, lambda t: 1 - t]
    bad = 0
    for G in range(16):
        tabs = set()
        for u in un:
            for v in un:
                for h in un:
                    tabs.add(tuple(h((G >> (2 * u(a) + v(b))) & 1) for a in (0, 1) for b in (0, 1)))
        xor = (0, 1, 1, 0) in tabs or (1, 0, 0, 1) in tabs
        andf = any(t in tabs for t in [(0, 0, 0, 1), (1, 1, 1, 0)])
        if xor and andf:
            bad += 1
    assert bad == 0
    print("S3a no binary gate yields both XOR (or XNOR) and AND (or NAND) after unary pre/post-processing: 16 gates checked")


# ---------------------------------------------------------------- S3b
def S3b(n, gmax, samples):
    N = 1 << n
    full = (1 << N) - 1
    var = []
    for i in range(n):
        t = 0
        for x in range(N):
            if (x >> i) & 1:
                t |= 1 << x
        var.append(t)
    sing = [1 << i for i in range(n)]
    cos = [(N - 1) ^ (1 << i) for i in range(n)]
    dbl = [(1 << i) | (1 << j) for i in range(n) for j in range(i)]
    cod = [(N - 1) ^ d for d in dbl]
    posmask = sum(1 << s for s in sing) | (1 << (N - 1))
    ops = [lambda a, b: a & b, lambda a, b: a | b, lambda a, b: a ^ b, lambda a, b: a & ~b, lambda a, b: ~a & b,
           lambda a, b: ~(a & b), lambda a, b: ~(a | b), lambda a, b: ~(a ^ b), lambda a, b: a | ~b, lambda a, b: ~a | b]
    found = 0
    minslack = None
    hist = {}
    for _ in range(samples):
        g = rnd.randrange(n - 1, gmax + 1)
        nodes = var[:]
        used = [0] * (n + g)
        # biased towards chains so that the positives are often accepted
        for k in range(g):
            a = n + k - 1 if (k > 0 and rnd.random() < 0.7) else rnd.randrange(n + k)
            b = rnd.randrange(n + k)
            if a == b:
                b = (b + 1) % (n + k)
            op = ops[rnd.randrange(10)] if rnd.random() < 0.5 else ops[rnd.choice((0, 2, 2, 1))]
            nodes.append(op(nodes[a], nodes[b]) & full)
        out = nodes[-1]
        if out & 1:
            out = ~out & full  # allow a free output negation
        if out & 1 or (out & posmask) != posmask:
            continue
        found += 1
        u = sum(1 for c in cos if (out >> c) & 1)
        v = sum(1 for d in dbl if (out >> d) & 1) + sum(1 for d in cod if (out >> d) & 1)
        slack = g - (2 * n - 2 - u - v)
        assert slack >= 0, (n, g, u, v)
        assert g >= n - 1
        if minslack is None or slack < minslack:
            minslack = slack
        if u + v == 0:
            hist[g] = hist.get(g, 0) + 1
    print("S3b n=%d: %d sampled circuits (<= %d gates) accept all positives and reject zero; g >= 2n-2-u-v always; "
          "min slack %s; error-free on the four layers by size: %s" % (n, found, gmax, minslack, dict(sorted(hist.items()))))


# ---------------------------------------------------------------- S3c
def S3c(n, gmax, samples):
    """Structural lemma on arbitrary circuits: if the critical paths of x_i, x_j meet, then all restrictions of
    the output to (x_i, x_j) that depend on both variables have the same affine type."""
    N = 1 << n
    full = (1 << N) - 1
    var = []
    for i in range(n):
        t = 0
        for x in range(N):
            if (x >> i) & 1:
                t |= 1 << x
        var.append(t)
    ops = [lambda a, b: a & b, lambda a, b: a | b, lambda a, b: a ^ b, lambda a, b: a & ~b, lambda a, b: ~(a & b),
           lambda a, b: ~(a | b), lambda a, b: ~(a ^ b), lambda a, b: a | ~b]
    pairs = mixed = meet_both = nomeet_mixed = 0
    for _ in range(samples):
        g = rnd.randrange(n - 1, gmax + 1)
        nodes = var[:]
        ins = [None] * n
        for k in range(g):
            a = rnd.randrange(n + k)
            b = rnd.randrange(n + k - 1)
            if b >= a:
                b += 1
            nodes.append(ops[rnd.randrange(8)](nodes[a], nodes[b]) & full)
            ins.append((a, b))
        # live vertices and out-degrees
        live = {n + g - 1}
        for v in range(n + g - 1, n - 1, -1):
            if v in live:
                live.update(ins[v])
        outs = {v: [] for v in live}
        for v in live:
            if v >= n:
                for a in ins[v]:
                    outs[a].append(v)
        end = {}
        for i in range(n):
            if i not in live:
                continue
            v = i
            path = [v]
            while v != n + g - 1 and len(outs[v]) == 1:
                v = outs[v][0]
                path.append(v)
            end[i] = v
        out = nodes[-1]
        for i in end:
            for j in end:
                if j <= i:
                    continue
                types = set()
                others = [t for t in range(n) if t not in (i, j)]
                for vals in range(1 << (n - 2)):
                    base = 0
                    for idx, t in enumerate(others):
                        if (vals >> idx) & 1:
                            base |= 1 << t
                    tt = [(out >> (base | (a << i) | (b << j))) & 1 for a in (0, 1) for b in (0, 1)]
                    dep_i = tt[0] != tt[2] or tt[1] != tt[3]
                    dep_j = tt[0] != tt[1] or tt[2] != tt[3]
                    if dep_i and dep_j:
                        types.add((tt[0] ^ tt[1] ^ tt[2] ^ tt[3]) == 0)  # True = affine
                pairs += 1
                if end[i] == end[j]:
                    assert len(types) <= 1, (ins, i, j)
                    meet_both += len(types) == 1
                elif len(types) == 2:
                    nomeet_mixed += 1
    print("S3c n=%d: %d pairs of inputs in %d random circuits; pairs with meeting critical paths and an essential "
          "two-variable restriction: %d, never of both affine types; pairs with disjoint paths showing both types: %d"
          % (n, pairs, samples, meet_both, nomeet_mixed))


# ---------------------------------------------------------------- S4
def matchings(items):
    if not items:
        yield []
        return
    a = items[0]
    for i in range(1, len(items)):
        rest = items[1:i] + items[i + 1:]
        for m in matchings(rest):
            yield [(a, items[i])] + m


def df(m):  # double factorial with (-1)!! = 1
    r = 1
    while m > 1:
        r *= m
        m -= 2
    return r


def S4():
    for n in (6, 8, 10):
        Ms = list(matchings(list(range(n))))
        assert len(Ms) == df(n - 1)
        # distribution of |y| by weight (by symmetry take x = first a ones... no: H uses fixed coordinates, so enumerate all x)
        res = {}
        for b, par in [(2, 0), (3, 0), (5, 0), (2, 1), (3, 1), (4, 1)]:
            worst = Fraction(0)
            for x in range(1 << n):
                w = wt(x)
                H = 1 if wt(x & 0b111) >= 2 else 0
                acc = Fraction(0)
                for M in Ms:
                    q = sum(((x >> i) ^ (x >> j)) & 1 for i, j in M)
                    if H:
                        acc += 1 if q == 0 else 0
                    else:
                        if q >= 1 and (not par or q % 2 == 1):
                            acc += Fraction(1, b ** (q - 1))
                acc /= len(Ms)
                if w == 1 or w == n:
                    assert acc == 1
                elif w == 0 or w == n - 1:
                    assert acc == 0
                else:
                    worst = max(worst, acc)
            bound = Fraction(3, n - 1) + Fraction(1, b ** 2 if par else b)
            assert worst <= bound
            res[(b, par)] = (worst, bound)
        # formulas
        for a in range(2, n - 1):
            x = (1 << a) - 1
            p0 = Fraction(sum(1 for M in Ms if all(((x >> i) ^ (x >> j)) & 1 == 0 for i, j in M)), len(Ms))
            p1 = Fraction(sum(1 for M in Ms if sum(((x >> i) ^ (x >> j)) & 1 for i, j in M) == 1), len(Ms))
            if a % 2 == 0:
                assert p0 == Fraction(df(a - 1) * df(n - a - 1), df(n - 1)) <= Fraction(1, n - 1) and p1 == 0
            else:
                assert p1 == Fraction(a * (n - a) * df(a - 2) * df(n - a - 2), df(n - 1)) <= Fraction(3, n - 1) and p0 == 0
        print("S4 n=%d (%d matchings): exact worst false acceptance / bound: " % (n, len(Ms)) +
              "; ".join("b=%d%s %s <= %s" % (b, " parity" if par else "", res[(b, par)][0], res[(b, par)][1]) for b, par in res))
    for n in (7, 9):
        Ms = list(matchings(list(range(n - 1))))  # coordinate n-1 is the unmatched bit a
        res = {}
        for b, par in [(2, 0), (3, 0), (2, 1), (3, 1)]:
            worst = Fraction(0)
            for x in range(1 << n):
                w = wt(x)
                a = (x >> (n - 1)) & 1
                H = 1 if wt(x & 0b111) >= 2 else 0
                acc = Fraction(0)
                for M in Ms:
                    q = sum(((x >> i) ^ (x >> j)) & 1 for i, j in M)
                    if H:
                        acc += 1 if (a == 1 and q == 0) else 0
                    else:
                        tokens = q + a
                        if par and tokens % 2 == 0:
                            continue
                        if a == 1:
                            acc += 1 if q == 0 else 0  # dedicated bucket: any paired token is a second bucket
                        elif q >= 1:
                            acc += Fraction(1, b ** (q - 1))
                acc /= len(Ms)
                if w == 1 or w == n:
                    assert acc == 1, (n, x, acc)
                elif w == 0 or w == n - 1:
                    assert acc == 0, (n, x, acc)
                else:
                    worst = max(worst, acc)
            bound = Fraction(3, n - 2) + Fraction(1, b ** 2 if par else b)
            assert worst <= bound
            res[(b, par)] = (worst, bound)
        print("S4 odd n=%d: positives accepted with certainty, weights 0 and n-1 always rejected; worst / bound: " % n +
              "; ".join("b=%d%s %s <= %s" % (b, " parity" if par else "", res[(b, par)][0], res[(b, par)][1]) for b, par in res))


# ---------------------------------------------------------------- S5
def S5():
    out = []
    for n, b, par in [(8, 2, 0), (8, 3, 1), (10, 3, 0), (10, 4, 1), (12, 3, 1)]:
        k = n // 2
        maxg = 0
        for _ in range(6):
            perm = list(range(n))
            rnd.shuffle(perm)
            M = [(perm[2 * i], perm[2 * i + 1]) for i in range(k)]
            hsh = [rnd.randrange(b) for _ in range(k)]
            for x in range(1 << n):
                g = 0
                xb = [(x >> i) & 1 for i in range(n)]
                y = [xb[i] ^ xb[j] for i, j in M]; g += k
                bucket = [None] * b
                for t, hv in zip(y, hsh):
                    if bucket[hv] is None:
                        bucket[hv] = t
                    else:
                        bucket[hv] |= t; g += 1
                occ = [w for w in bucket if w is not None]
                anyb, two = occ[0], 0
                for w in occ[1:]:
                    two = two | (anyb & w); g += 2
                    anyb = anyb | w; g += 1
                one = anyb & (1 - two); g += 1           # exactly one bucket occupied
                if par:
                    P = 0
                    for t in y:
                        P ^= t
                    g += k - 1
                    one &= P; g += 1
                H = (xb[0] & xb[1]) | (xb[2] & (xb[0] | xb[1])); g += 4
                res = ((1 - anyb) & H) | (one & (1 - H)); g += 3
                # semantic description
                q = sum(y)
                wv = len({hv for t, hv in zip(y, hsh) if t})
                sem = (wv == 0) if H else (wv == 1 and (not par or q % 2 == 1))
                assert res == int(sem)
                w = wt(x)
                if w in (1, n):
                    assert res == 1
                if w in (0, n - 1):
                    assert res == 0
                maxg = max(maxg, g)
        lead = n + (k - 1 if par else 0)
        out.append("n=%d b=%d%s: %d gates = %s + %d" % (n, b, " parity" if par else "", maxg, "1.5n-1" if par else "n", maxg - lead))
    print("S5 gate-level circuit agrees with the description on the whole cube:", "; ".join(out))


if __name__ == "__main__":
    S2(); S3a(); S3b(5, 9, 400000); S3b(6, 11, 300000); S3c(5, 9, 6000); S3c(6, 10, 2500); S4(); S5()
    print("ALL TESTS PASSED")
