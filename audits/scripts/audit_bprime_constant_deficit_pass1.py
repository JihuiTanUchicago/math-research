#!/usr/bin/env python3
"""Second AI audit, run 226: proofs/MILESTONE_B_PRIME_CONSTANT_DEFICIT_EQUIVALENCE_CHATGPT.md (round 31)
T1 Section 2: strip simulation by pseudo-complements.  A circuit WITH NOT gates for a monotone f (Shannon
   expansion) is put in dual rail; every negative literal port i is fed with h_i(y) = F(0,y) OR [|y| >= b],
   computed recursively as a strip of width d-1 of f|_{x_i=0} (a threshold when d = 1).  The output must be
   F_{a,b}(x) for every x, a <= b.  Also: the sandwich F(0,y) <= h_i(y) <= F(1,y), and the gate recurrence.
T2 Section 3: nested inverter on all nested inputs of length 2^ell - 1: outputs, number of NOT gates = ell,
   number of gates < 4 * 2^ell; w_i nested.
T3 Section 3: assembly f = OR_j H_j AND NOT Thr_{a_{j+1}} with the inverter, end to end, NOT count <= t;
   K <= 2^t and the size formula C(n, c, s) against the recurrences.
Standard library only.  Usage: python3 audits/scripts/audit_bprime_constant_deficit_pass1.py
"""
import math, random
from functools import lru_cache

rnd = random.Random(2026121406)


def rand_monotone_tt(n):
    ms = [sum(1 << i for i in rnd.sample(range(n), rnd.randint(1, min(n, 3)))) for _ in range(rnd.randint(1, 5))]
    return tuple(int(any(x & m == m for m in ms)) for x in range(1 << n))


def restrict0(tt, m, i):
    """truth table of f|_{x_i = 0} on the remaining m-1 bits (bit i removed, higher bits shifted down)"""
    out = []
    for y in range(1 << (m - 1)):
        lo = y & ((1 << i) - 1)
        hi = y >> i
        out.append(tt[lo | hi << (i + 1)])
    return tuple(out)


def drop(x, i):
    return (x & ((1 << i) - 1)) | (x >> (i + 1) << i)


def shannon_dual_rail(tt, m, pos, neg):
    """Evaluate the Shannon-expansion circuit of f, f = (x_top AND f1) OR (NOT x_top AND f0), with the positive
    literal ports fed by pos[i] and the negative literal ports by neg[i].  The circuit is monotone in all ports and
    computes f when neg[i] = 1 - pos[i]; it is a genuine circuit with NOT gates (not a monotone circuit of f)."""
    def ev(lo, size, top):
        if top < 0:
            return tt[lo]
        half = size >> 1
        f0 = ev(lo, half, top - 1)
        f1 = ev(lo + half, half, top - 1)
        return (pos[top] & f1) | (neg[top] & f0)
    return ev(0, 1 << m, m - 1)


@lru_cache(maxsize=None)
def strip_eval(tt, m, a, b, x):
    """value at x of the MONOTONE circuit of Section 2 for F_{a,b} (0 below weight a, f on [a,b], 1 above b)"""
    assert 0 <= a <= b <= m
    d = b - a + 1
    wt = bin(x).count("1")
    pos = [x >> i & 1 for i in range(m)]
    neg = []
    for i in range(m):
        y = drop(x, i)
        if d == 1:
            hi = int(bin(y).count("1") >= a)
        else:
            hi = strip_eval(restrict0(tt, m, i), m - 1, a, b - 1, y)
        neg.append(hi)
    fval = shannon_dual_rail(tt, m, pos, neg)
    return int(wt >= b + 1) | (int(wt >= a) & fval)


def F_true(tt, m, a, b, x):
    wt = bin(x).count("1")
    return 0 if wt < a else (1 if wt > b else tt[x])


def T1():
    cases = 0
    for n in range(1, 7):
        for _ in range(12 if n < 6 else 5):
            tt = rand_monotone_tt(n)
            for a in range(0, n + 1):
                for b in range(a, min(n, a + (3 if n >= 5 else 6)) + 1):
                    for x in range(1 << n):
                        assert strip_eval(tt, n, a, b, x) == F_true(tt, n, a, b, x), (n, tt, a, b, x)
                    # sandwich F(0,y) <= h_i(y) <= F(1,y) with h_i(y) = F(0,y) OR [|y| >= b]
                    for i in range(n):
                        for x in range(1 << n):
                            if x >> i & 1:
                                continue
                            h = F_true(tt, n, a, b, x) | int(bin(x).count("1") >= b)
                            assert F_true(tt, n, a, b, x) <= h <= F_true(tt, n, a, b, x | 1 << i)
                            # h_i is the strip of width d-1 of f|_{x_i=0} (threshold if d = 1)
                            y = drop(x, i)
                            want = int(bin(y).count("1") >= a) if a == b else F_true(restrict0(tt, n, i), n - 1, a, b - 1, y)
                            assert h == want
                    cases += 1
    # negative control: feeding the constant 0 (or 1) instead of h_i breaks the simulation
    tt = tuple(int(bin(x).count("1") >= 2) for x in range(8))
    bad = sum(shannon_dual_rail(tt, 3, [x >> i & 1 for i in range(3)], [0] * 3) != tt[x] for x in range(8))
    assert bad > 0
    # gate recurrence: size(d) <= B + n size(d-1), size(0) <= 2(n+1)^2 <= B  ==>  size(d) <= B sum_{j<=d} n^j
    for n in (3, 10, 100):
        for s in (0, 5, 10 ** 4):
            B = 2 * s + 4 * (n + 1) ** 2 + 4
            size = 2 * (n + 1) ** 2
            assert size <= B
            for d in range(1, 8):
                size = B + n * size
                assert size <= B * sum(n ** j for j in range(d + 1))
    print(f"T1 Section 2: pseudo-complement substitution in a dual-rail circuit with NOT gates reproduces F_(a,b) "
          f"on {cases} (f, a, b) triples, n <= 6; sandwich and the identity h_i = strip of width d-1 verified; "
          f"negative control fails as expected; gate recurrence OK")


class Counter:
    def __init__(self):
        self.gates = 0
        self.nots = 0


def nested_invert(z, cnt):
    """z nested (nonincreasing) of length 2^ell - 1; returns the list of complements, as in Section 3"""
    L = len(z)
    if L == 0:
        return []
    m = (L + 1) // 2
    b0 = 1 - z[m - 1]; cnt.nots += 1; cnt.gates += 1
    w = []
    for i in range(1, m):
        w.append(z[m + i - 1] | (z[i - 1] & b0)); cnt.gates += 2
    assert all(w[i] >= w[i + 1] for i in range(len(w) - 1))
    nw = nested_invert(w, cnt)
    out = [None] * L
    out[m - 1] = b0
    for i in range(1, m):
        out[i - 1] = b0 & nw[i - 1]; cnt.gates += 1
        out[m + i - 1] = b0 | nw[i - 1]; cnt.gates += 1
    return out


def T2():
    for ell in range(0, 9):
        L = 2 ** ell - 1
        for ones in range(L + 1):
            z = [1] * ones + [0] * (L - ones)
            cnt = Counter()
            out = nested_invert(z, cnt)
            assert out == [1 - v for v in z]
            assert cnt.nots == ell and cnt.gates < 4 * 2 ** ell
            assert cnt.gates == sum(4 * (2 ** (lv - 1) - 1) + 1 for lv in range(1, ell + 1))
    print("T2 Section 3: nested inverter correct on all nested inputs of length 2^ell - 1, ell <= 8; "
          "exactly ell NOT gates; gates = sum of 4(m-1)+1 < 4 * 2^ell")


def T3():
    runs = 0
    for n in range(3, 8):
        for c in range(1, 3):
            if n <= 2 ** c:
                continue
            D = 2 ** c
            K = -(-n // D)
            t = math.ceil(math.log2(n)) - c
            ell = math.ceil(math.log2(K)) if K > 1 else 0
            assert K <= 2 ** t and ell <= t
            bounds = [1 + j * D for j in range(K)] + [n + 1]          # a_1 = 1, ..., a_{K+1} = n + 1
            assert all(1 <= bounds[j + 1] - bounds[j] <= D for j in range(K))
            for _ in range(4 if n < 7 else 2):
                tt = rand_monotone_tt(n)
                if tt[0]:
                    continue
                for x in range(1 << n):
                    wt = bin(x).count("1")
                    z = [int(wt >= bounds[j + 1]) for j in range(K - 1)]            # K - 1 nested thresholds
                    z += [0] * (2 ** ell - 1 - len(z))
                    cnt = Counter()
                    nz = nested_invert(z, cnt)
                    assert cnt.nots == ell
                    val = 0
                    for j in range(K):
                        Hj = strip_eval(tt, n, bounds[j], bounds[j + 1] - 1, x)
                        comp = nz[j] if j < K - 1 else 1                          # last boundary threshold is 0
                        val |= Hj & comp
                    assert val == tt[x]
                runs += 1
    # arithmetic of the statement: K <= 2^t for all n > 2^c; inverter < 8K; C = n^(2^c + O(1)) (s + 1)
    for c in range(1, 6):
        for n in range(2 ** c + 1, 5000):
            D = 2 ** c
            K = -(-n // D)
            t = (n - 1).bit_length() - c
            assert t >= 1 and K <= 2 ** t
            ell = (K - 1).bit_length()
            assert ell <= t and 4 * 2 ** ell <= 8 * K
        for n in (2 ** c + 1, 10 ** 3, 10 ** 6):
            for s in (0, n, n ** 3):
                D = 2 ** c
                K = -(-n // D)
                B = 2 * s + 4 * (n + 1) ** 2 + 4
                C = K * B * sum(n ** j for j in range(D + 1)) + 2 * (n + 1) ** 2 + 10 * K
                assert C <= 40 * n ** (D + 3) * (s + 1)
    print(f"T3 Section 3: end-to-end compiler (strips + nested inverter) reproduces f on {runs} random monotone "
          f"functions, 3 <= n <= 7, c = 1, 2, with ell <= t NOT gates; K <= 2^t and inverter < 8K for n < 5000, "
          f"c <= 5; C(n,c,s) <= 40 n^(2^c+3) (s+1) on the sampled values")


if __name__ == "__main__":
    T1(); T2(); T3()
    print("all tests passed")
