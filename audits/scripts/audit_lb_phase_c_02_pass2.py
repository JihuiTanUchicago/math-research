#!/usr/bin/env python3
"""Audit pass 2 of proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_02.md (LB12, LB13).
Independent of experiments/exterior-lb/phase_c2_check.py (not read).

For a four-column orthogonal array C (strength 2, index 1, odd side q) over
a finite commutative ring, build F_c, B, D, check the LB12 identity
Q = BD + sum_{c<d} F_c F_d, then compute by elimination the kernel of
mu : Lambda^2 S -> Lambda^4 V, S = span(F_c) + span(B, D), and the ranks of
all lifts of Q in Lambda^2 S.

Cases: the code of the note for p = 3, 5 (sanity), and codes OUTSIDE the
hypothesis of LB13: Z/9 with the same four forms, F_9 with (a, b, a+b, a+wb),
and p = 5, 7 with fourth form a + m b, m != 2.
Usage: python3 audit_lb_phase_c_02_pass2.py
"""
import itertools, sys, time

def pmul(P, Q):
    out = set()
    for a in P:
        for b in Q:
            if a & b == 0:
                out ^= {a | b}
    return out

def run(name, elems, code):
    t0 = time.time()
    q = len(elems); N = len(code); idx = {e: i for i, e in enumerate(elems)}
    assert N == q * q
    # orthogonal array test
    for i, j in itertools.combinations(range(4), 2):
        assert len({(c[i], c[j]) for c in code}) == N
    var = lambda i, u: 1 << (i * q + idx[u])
    F = [set(var(i, c[i]) | var(j, c[j]) for i, j in itertools.combinations(range(4), 2)) for c in code]
    L = [set(var(i, u) for u in elems) for i in range(4)]
    B = pmul(L[0], L[1]); D = pmul(L[2], L[3])
    Qm = set(var(0, c[0]) | var(1, c[1]) | var(2, c[2]) | var(3, c[3]) for c in code)
    S = F + [B, D]; n = len(S)
    mon = {}
    def vec(P):
        v = 0
        for m in P:
            if m not in mon: mon[m] = len(mon)
            v |= 1 << mon[m]
        return v
    pairs = list(itertools.combinations(range(n), 2))
    prods = {}
    tot = set()
    for (i, j) in pairs:
        P = pmul(S[i], S[j]); prods[(i, j)] = vec(P)
        if j < N: tot ^= P
    BD = pmul(B, D)
    assert tot ^ BD == Qm, "LB12 identity fails"
    # elimination with combination masks
    piv = {}; ker = []
    def reduce(v, c):
        while v:
            h = v.bit_length() - 1
            if h in piv:
                pv, pc = piv[h]; v ^= pv; c ^= pc
            else:
                return v, c, h
        return 0, c, -1
    wdim = 0
    for k, pr in enumerate(pairs):
        v, c, h = reduce(prods[pr], 1 << k)
        if v: piv[h] = (v, c)
        else:
            ker.append(c)
            if pr[1] < N: wdim += 1
    # expected kernel elements of the note
    def comb(terms):
        c = 0
        for (i, j) in terms: c ^= 1 << pairs.index((min(i, j), max(i, j)))
        return c
    iB, iD = N, N + 1
    k1 = comb([(c, iB) for c in range(N)] + [(iB, iD)])
    k2 = comb([(c, iD) for c in range(N)] + [(iB, iD)])
    # span test
    def inspan(x, gens):
        bas = {}
        def red(v):
            while v:
                h = v.bit_length() - 1
                if h in bas: v ^= bas[h]
                else: return v
            return 0
        for g in gens:
            g = red(g)
            if g: bas[g.bit_length() - 1] = g
        return red(x) == 0
    exp = len(ker) == 2 and inspan(k1, ker) and inspan(k2, ker)
    # ranks of all lifts (only when the kernel is small)
    def rank(c):
        rows = [0] * n
        for k, (i, j) in enumerate(pairs):
            if c >> k & 1: rows[i] |= 1 << j; rows[j] |= 1 << i
        r = 0; bas = {}
        for v in rows:
            while v:
                h = v.bit_length() - 1
                if h in bas: v ^= bas[h]
                else: bas[h] = v; r += 1; break
        return r
    H0 = comb([(c, d) for c in range(N) for d in range(c + 1, N)] + [(iB, iD)])
    ranks = None
    if len(ker) <= 12:
        ranks = {}
        for bits in range(1 << len(ker)):
            c = H0
            for t in range(len(ker)):
                if bits >> t & 1: c ^= ker[t]
            r = rank(c); ranks[r] = ranks.get(r, 0) + 1
    print("%-28s q=%d N=%d dimS=%d kernel dim=%d (on Lambda^2 W: %d) kernel as in LB13: %s lift ranks: %s  [%.1fs]"
          % (name, q, N, n, len(ker), wdim, exp, sorted(ranks.items()) if ranks else "not enumerated", time.time() - t0))
    sys.stdout.flush()
    return len(ker), wdim, ranks

def zmod(q, m=2):
    E = list(range(q))
    return E, [(a, b, (a + b) % q, (a + m * b) % q) for a in E for b in E]

def f9():
    # F_9 = F_3[i], i^2 = -1; elements (x, y) = x + y i ; w = 1 + i (a generator)
    E = [(x, y) for x in range(3) for y in range(3)]
    add = lambda s, t: ((s[0] + t[0]) % 3, (s[1] + t[1]) % 3)
    mul = lambda s, t: ((s[0] * t[0] - s[1] * t[1]) % 3, (s[0] * t[1] + s[1] * t[0]) % 3)
    w = (1, 1)
    return E, [(a, b, add(a, b), add(a, mul(w, b))) for a in E for b in E]

if __name__ == "__main__":
    for p in (3, 5):
        k, w, r = run("note, p=%d" % p, *zmod(p))
        assert k == 2 and w == 0 and r == {p * p + 1: 4}
    for p, m in ((5, 3), (5, 4), (7, 3), (7, 4), (7, 5), (7, 6)):
        run("p=%d, a+%db" % (p, m), *zmod(p, m))
    run("F_9, a+wb", *f9())
    run("Z/9, a+2b", *zmod(9))
