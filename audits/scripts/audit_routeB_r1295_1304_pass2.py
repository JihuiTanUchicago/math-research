#!/usr/bin/env python3
"""Audit run 357, row 26c-5zp pass 2 (rounds 1295 to 1304; Sections 155 to 164 of
proofs/MILESTONE_B_FILTERS_CLAUDE.md).  Standard library only.

mode bindiff M a b [offsets...]:
    Lemma BIN-DIFF (R356) in exact integer arithmetic at large M (queued item of row 26c-5zp:
    M >= 40000).  p' = a/b.  For x = M p' + off and EVERY 1 <= j <= sigma^2/4 the effective
    constant  C_eff = ( |Delta^j P(x)| / max_{0<=i<=j} P(x+i) )^(1/j) * sigma/(1+|z|+sqrt(j))
    is computed from a full difference table of the integers C(M,x+i) a^i (b-a)^(J-i).
mode edge:
    Proposition EDGE / DEG-EDGE (a) from the DEFINITION of the tail: for K of size k and every
    graph H on K, E_B[Tail_{v0}(f)] with f(U) = [B + c(H) + absent_H(U) >= theta], B ~ Bin(M,1/2),
    Tail_{v0}(f) = sum_{S in K, |S| >= v0} Moebius_f(S), is computed exactly (integers / 2^M) and
    compared with the formula of R354: sum_j (Delta^j w)_1 #{(j+1)-sets of absent pairs of H
    spanning >= v0 vertices}, w_r = Pr[B = theta - c - r].  Then the average over H ~ G(k,1/2)
    is normalised by Pr[B = theta] sigma^-(ceil(v0/2)-1).
"""
import sys, math
from itertools import combinations
from fractions import Fraction

def biglog(n):
    n = abs(n)
    if n == 0: return float('-inf')
    s = n.bit_length() - 900
    return math.log(n >> s) + s * math.log(2) if s > 0 else math.log(n)

def bindiff(M, a, b, offs):
    p = a / b
    sig2 = M * p * (1 - p); sig = math.sqrt(sig2)
    J = int(sig2 / 4)
    assert (M * a) % b == 0
    mean = M * a // b
    worst_all = (0, None)
    for off in offs:
        x = mean + off; z = off / sig
        assert abs(z) <= sig / 4 + 1e-9
        c = math.comb(M, x) * (b - a) ** J
        row = [c]
        for i in range(J):
            c = c * (M - x - i) * a // ((x + i + 1) * (b - a))
            row.append(c)
        # exactness of the recurrence
        assert row[J] == math.comb(M, x + J) * a ** J
        logs = [biglog(v) for v in row]
        pm = []; m = float('-inf')
        for v in logs:
            m = max(m, v); pm.append(m)
        worst = (0, 0); c1 = None
        cur = row
        for j in range(1, J + 1):
            cur = [cur[i + 1] - cur[i] for i in range(len(cur) - 1)]
            d = cur[0]
            ce = math.exp((biglog(d) - pm[j]) / j) * sig / (1 + abs(z) + math.sqrt(j)) if d else 0.0
            if j == 1: c1 = ce
            if ce > worst[0]: worst = (ce, j)
        print(f"M={M} p'={a}/{b} sigma={sig:.2f} J={J} off={off} z={z:.3f}: C_eff(j=1)={c1:.4f} "
              f"max over all j <= J: {worst[0]:.4f} at j={worst[1]}", flush=True)
        if worst[0] > worst_all[0]: worst_all = (worst[0], (off, worst[1]))
    print("overall max C_eff", worst_all, flush=True)

def edge():
    for k, v0s in ((4, (3, 4)), (5, (3, 4, 5)), (6, (5, 6))):
        V = range(k); pairs = list(combinations(V, 2)); m = len(pairs)
        subsets = [frozenset(S) for r in range(k + 1) for S in combinations(V, r)]
        for M in (200, 800, 3200):
            sig = math.sqrt(M) / 2
            binom = [math.comb(M, i) for i in range(M + 1)]
            suf = [0] * (M + 2)
            for i in range(M, -1, -1): suf[i] = suf[i + 1] + binom[i]
            G = lambda r: suf[0] if r <= 0 else (0 if r > M else suf[r])   # 2^M Pr[B >= r]
            P = lambda r: binom[r] if 0 <= r <= M else 0
            for zz in (0, 1, 3):
                theta = M // 2 + m // 2 + int(round(zz * sig))
                for v0 in v0s:
                    tot = 0; mism = 0
                    step = 1 if k <= 5 else 37          # k = 6: sample of the 32768 graphs
                    cnt = 0
                    for code in range(0, 1 << m, step):
                        cnt += 1
                        absent = [pairs[i] for i in range(m) if not code >> i & 1]
                        c = m - len(absent)
                        # definition
                        fU = {U: G(theta - c - sum(1 for (u, w) in absent if u in U and w in U)) for U in subsets}
                        tail = 0
                        for S in subsets:
                            if len(S) >= v0:
                                for U in subsets:
                                    if U <= S:
                                        tail += (-1) ** (len(S) - len(U)) * fU[U]
                        # formula of R354 (weights w_r = P(theta - c - r), r >= 1)
                        na = len(absent); form = 0
                        w = [P(theta - c - r) for r in range(1, na + 2)]
                        diffs = []; cur = w
                        for j in range(na + 1):
                            diffs.append(cur[0]); cur = [cur[i + 1] - cur[i] for i in range(len(cur) - 1)]
                            if not cur: break
                        for j in range(max(0, -(-v0 // 2) - 1), na):
                            T = sum(1 for Q in combinations(absent, j + 1)
                                    if len(set(v for e in Q for v in e)) >= v0)
                            form += diffs[j] * T
                        if form != tail: mism += 1
                        if step == 1: tot += tail          # p' = 1/2: uniform over H
                    line = f"k={k} M={M} z={zz} v0={v0}: graphs {cnt}, mismatches definition vs R354 formula: {mism}"
                    if step == 1:
                        ratio = Fraction(tot, (1 << m) * max(P(theta), 1)) * sig ** (-(-v0 // 2) - 1)
                        line += f"; E[Tail]/(Pr[B=theta] sigma^-(ceil(v0/2)-1)) = {float(ratio):.4f}"
                    print(line, flush=True)

if __name__ == "__main__":
    if sys.argv[1] == "bindiff":
        bindiff(int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), [int(t) for t in sys.argv[5:]])
    else:
        edge()
