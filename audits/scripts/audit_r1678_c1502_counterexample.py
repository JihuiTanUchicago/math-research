#!/usr/bin/env python3
"""Audit run 140: independent verification (pure Python, written separately from the C checker) of a
counterexample to C1502 (greedy low-rank basis) at d = 5, t = 3, and a search over ALL bases of F2^5
for C1501 on the same forms.

Normal form: B(x,z)_k = x_k z_k + x^T A_k z, A_k alternating.  M_x has row k = x_k e_k + x^T A_k.
R_t = {x : rank M_x <= t}.  Pairs (i<j) in lexicographic order; pair string per k.
"""
import itertools, sys
d = 5
PAIRS = [(i, j) for i in range(d) for j in range(i + 1, d)]
FORMS = {
 "F1 (ties ascending fail)":  ["0100000111", "1110011100", "0101100100", "0011001011", "0011001011"],
 "F2 (ties descending fail)": ["1101000001", "1010011100", "0111100101", "1101001101", "1010110110"],
 "F3 (ties ascending fail)":  ["1101100101", "1111100110", "1111100110", "1110101011", "0000001111"],
 "F4 (ties descending fail)": ["0101101111", "0000110000", "1001111111", "1111001000", "1100010111"],
 "F5 (BOTH tie orders fail)": ["0001011110", "0000010110", "1011111010", "1011011000", "1011011110"],
}
def rank(rows):
    rows = list(rows); r = 0
    for b in range(d):
        p = next((i for i in range(r, len(rows)) if rows[i] >> b & 1), None)
        if p is None: continue
        rows[r], rows[p] = rows[p], rows[r]
        for i in range(len(rows)):
            if i != r and rows[i] >> b & 1: rows[i] ^= rows[r]
        r += 1
    return r
def ranks_of(form):
    A = [[[0] * d for _ in range(d)] for _ in range(d)]
    for k in range(d):
        for p, (i, j) in enumerate(PAIRS):
            if form[k][p] == "1": A[k][i][j] = A[k][j][i] = 1
    out = []
    for x in range(1 << d):
        xb = [x >> i & 1 for i in range(d)]
        rows = []
        for k in range(d):
            row = [sum(xb[i] * A[k][i][j] for i in range(d)) % 2 for j in range(d)]
            row[k] ^= xb[k]
            rows.append(sum(v << j for j, v in enumerate(row)))
        # sanity: M_x x = x
        assert all((bin(rows[k] & x).count("1") & 1) == xb[k] for k in range(d))
        out.append(rank(rows))
    return out
def coords(basis):
    c = {}
    for m in range(1 << d):
        x = 0
        for i in range(d):
            if m >> i & 1: x ^= basis[i]
        c[x] = m
    return c
def vc(points, c):
    best = 0
    for J in range(1, 1 << d):
        s = bin(J).count("1")
        if s > best and len({c[x] & J for x in points}) == 1 << s: best = s
    return best
def greedy(rk, desc):
    order = sorted(range(1, 1 << d), key=lambda x: (rk[x], -x if desc else x))
    basis, span = [], {0}
    for x in order:
        if x not in span:
            basis.append(x); span |= {y ^ x for y in span}
    return basis
def is_greedy(b, rk):
    """b can be produced by the greedy rule under SOME tie-breaking: sorted by rank, each element has
    minimal rank among the vectors outside the span of the earlier ones."""
    span = {0}
    for x in sorted(b, key=lambda x: rk[x]):
        if x in span: return False
        if rk[x] != min(rk[y] for y in range(1, 1 << d) if y not in span): return False
        span |= {y ^ x for y in span}
    return True
ALL_BASES = None
def all_bases():
    global ALL_BASES
    if ALL_BASES is None:
        ALL_BASES = [b for b in itertools.combinations(range(1, 1 << d), d) if rank(b) == d]
    return ALL_BASES
for name, form in FORMS.items():
    rk = ranks_of(form)
    N = [sum(1 for r in rk if r <= t) for t in range(d + 1)]
    Bn = [sum(__import__("math").comb(d, j) for j in range(t + 1)) for t in range(d + 1)]
    print(name); print("  ranks:", rk); print("  N_t:", N, "binomial sums:", Bn, "dominance:", all(a <= b for a, b in zip(N, Bn)))
    for desc in (0, 1):
        g = greedy(rk, desc); c = coords(g)
        v = [vc([x for x in range(1 << d) if rk[x] <= t], c) for t in range(d)]
        print("  greedy basis (ties %s):" % ("descending" if desc else "ascending"), g, "VC(R_t), t=0..4:", v,
              "C1502 holds" if all(v[t] <= t for t in range(d)) else "C1502 FAILS at t = %s" % [t for t in range(d) if v[t] > t])
    bases = all_bases()
    good_all = 0; good_t = [0] * d; ng = 0; ng_good = 0
    for b in bases:
        c = coords(b)
        ok = [vc([x for x in range(1 << d) if rk[x] <= t], c) <= t for t in range(d)]
        good_all += all(ok)
        if is_greedy(b, rk): ng += 1; ng_good += all(ok)
        for t in range(d): good_t[t] += ok[t]
    print("  all %d bases of F2^5: bases with VC(R_t) <= t for all t: %d; per t: %s" % (len(bases), good_all, good_t))
    print("  bases producible by the greedy rule under some tie-breaking: %d, of which good for all t: %d" % (ng, ng_good))
    sys.stdout.flush()
