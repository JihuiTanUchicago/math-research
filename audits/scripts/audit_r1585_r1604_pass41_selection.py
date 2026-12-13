#!/usr/bin/env python3
"""Audit pass 41 (run 204): rounds 1585 to 1604 of proofs/STATUS_ROUTE_B_CLAUDE.md.
Python 3 standard library only, exact rationals where stated.

T1  SHARP RANK-CODE SELECTION (R643, 465.3): P_p(d(gamma, z) <= r) <= P(Bin(n,p) <= r)
    for every center weight w, every r, n <= 40, p in a list (exact rationals), with a
    negative control at p > 1/2; the four values quoted in 465.3 (n = 200, beta = 0.15).
T2  RANK-CODE SELECTION end to end (R640 + R643): random families of n matrices over F2;
    for each r, beta_r n := 1 + max{|Delta| : rank(sum_Delta Lam) < 2r}; then exactly
    P_p(rank(sum gamma_c Lam_c) < r) <= P(Bin(n,p) <= beta_r n - 1)   (p <= 1/2)
    and <= sum_{j < beta_r n} C(n,j) max(p,1-p)^(n-j)   (every p).
T3  single monomial (note of run 127 after 451.2): E_S 2^(-arank_S) = 1 - 21 q^3/32 and the
    support bound of BIASED-ARANK equals 1 - 3 q^3/8, by full enumeration, exact.
T4  corrected remark 466.3 (note of run 130): f_T(q0) <= 2^(-arank T) (1 + 7 (1 - q0))^N and
    MONOTONE, on random symmetric trilinear forms of cubics, N = 5, 6, exact.
T5  PLANTED-REDUCTION degree count (468.1) for s = 3..40.
"""
import random, itertools
from fractions import Fraction as Fr
from math import comb

random.seed(20261213)

def binom_cdf(n, p, r):
    return sum(Fr(comb(n, j)) * p**j * (1 - p)**(n - j) for j in range(0, r + 1)) if r >= 0 else Fr(0)

def ball_prob(n, w, p, r):
    # center of weight w: distance = Bin(n-w, p) + Bin(w, 1-p)
    tot = Fr(0)
    for i in range(0, n - w + 1):
        pi = Fr(comb(n - w, i)) * p**i * (1 - p)**(n - w - i)
        for j in range(0, min(w, r - i) + 1) if r - i >= 0 else []:
            tot += pi * Fr(comb(w, j)) * (1 - p)**j * p**(w - j)
    return tot

def T1():
    cases = viol = 0
    for n in (6, 10, 17, 25, 40):
        for p in (Fr(1, 100), Fr(1, 10), Fr(1, 5), Fr(7, 20), Fr(1, 2)):
            cdf = [binom_cdf(n, p, r) for r in range(n + 1)]
            for w in range(n + 1):
                for r in range(n + 1):
                    cases += 1
                    if ball_prob(n, w, p, r) > cdf[r]:
                        viol += 1
    print("T1 ball measure <= P(Bin(n,p) <= r): cases %d, violations %d" % (cases, viol))
    # negative control p > 1/2
    n, p = 10, Fr(7, 10)
    neg = sum(1 for w in range(n + 1) for r in range(n + 1) if ball_prob(n, w, p, r) > binom_cdf(n, p, r))
    print("T1 control p = 0.7, n = 10: violations %d (expected > 0: hypothesis p <= 1/2 is needed)" % neg)
    for p in (Fr(1, 10), Fr(1, 5), Fr(3, 10), Fr(1, 2)):
        print("T1 n = 200, P(Bin <= 30), p = %s: %.3g" % (p, float(binom_cdf(200, p, 30))))

def rank_rows(rows):
    rows = list(rows); rk = 0
    while rows:
        piv = rows.pop()
        if piv:
            rk += 1
            low = piv & -piv
            rows = [x ^ piv if x & low else x for x in rows]
    return rk

def T2():
    inst = checks = viol1 = viol2 = nontriv = 0
    for trial in range(60):
        n = random.choice((7, 8, 9))
        R, Ccol = random.choice(((5, 5), (6, 6), (4, 7)))
        style = trial % 3
        fam = []
        for c in range(n):
            if style == 0:   # dense
                M = [random.getrandbits(Ccol) for _ in range(R)]
            elif style == 1: # sparse rows
                M = [random.getrandbits(Ccol) if random.random() < 0.5 else 0 for _ in range(R)]
            else:            # low rank summands (rank <= 2)
                M = [0] * R
                for _ in range(2):
                    u = random.getrandbits(R); v = random.getrandbits(Ccol)
                    M = [M[i] ^ (v if (u >> i) & 1 else 0) for i in range(R)]
            fam.append(M)
        rk = [0] * (1 << n)
        sums = [None] * (1 << n); sums[0] = [0] * R
        for g in range(1, 1 << n):
            low = (g & -g).bit_length() - 1
            prev = sums[g ^ (1 << low)]
            sums[g] = [prev[i] ^ fam[low][i] for i in range(R)]
            rk[g] = rank_rows(sums[g])
        inst += 1
        for r in range(1, min(R, Ccol) // 2 + 1):
            bn = 1 + max(bin(g).count("1") for g in range(1 << n) if rk[g] < 2 * r)  # every |Delta| >= bn has rank >= 2r
            if bn > n:
                continue
            for p in (Fr(1, 10), Fr(3, 10), Fr(1, 2), Fr(7, 10)):
                plow = sum(p**bin(g).count("1") * (1 - p)**(n - bin(g).count("1")) for g in range(1 << n) if rk[g] < r)
                mx = max(p, 1 - p)
                crude = sum(Fr(comb(n, j)) * mx**(n - j) for j in range(bn))
                checks += 1
                if plow > crude: viol1 += 1
                if p <= Fr(1, 2):
                    sharp = binom_cdf(n, p, bn - 1)
                    if plow > sharp: viol2 += 1
                    if sharp < 1 and plow > 0: nontriv += 1
    print("T2 RANK-CODE SELECTION: %d families, %d (family, r, p) checks, crude bound violations %d, sharp bound (p <= 1/2) violations %d, informative (0 < P(low), sharp bound < 1): %d"
          % (inst, checks, viol1, viol2, nontriv))

def trilinear_from_cubic(N, monos):
    # T(x,y,e_g) for the symmetric trilinear form of the cubic sum of monomials {i,j,k}
    def w(x, y):
        out = 0
        for (i, j, k) in monos:
            for (a, b, g) in ((i, j, k), (i, k, j), (j, k, i)):
                if ((x >> a) & (y >> b) ^ (x >> b) & (y >> a)) & 1:
                    out ^= 1 << g
        return out
    return w

def a_frac(N, w, S):
    # 2^(-a(S)) = P_{x,y in F2^S}(T(x,y,e_g) = 0 for g in S), exact
    subs = [x for x in range(1 << N) if x & ~S == 0]
    cnt = sum(1 for x in subs for y in subs if w(x, y) & S == 0)
    return Fr(cnt, len(subs) ** 2)

def T3():
    N = 3; w = trilinear_from_cubic(N, [(0, 1, 2)])
    ok = True
    for q in (Fr(3, 10), Fr(7, 10), Fr(1)):
        exact = sum(q**bin(S).count("1") * (1 - q)**(N - bin(S).count("1")) * a_frac(N, w, S) for S in range(8))
        # support bound: pairs iid, P(0,0) = 1 - 3q/4, each nonzero pair q/4
        sb = Fr(0)
        for x in range(8):
            for y in range(8):
                pr = Fr(1)
                for v in range(3):
                    pr *= (1 - 3 * q / 4) if not ((x >> v) & 1 or (y >> v) & 1) else q / 4
                if w(x, y) & (x | y) == 0:
                    sb += pr
        ok &= (exact == 1 - 21 * q**3 / 32) and (sb == 1 - 3 * q**3 / 8)
    print("T3 monomial: exact value 1 - 21 q^3/32 and support bound 1 - 3 q^3/8 at q = 0.3, 0.7, 1:", "agree" if ok else "DISAGREE")

def T4():
    forms = viol = mono_viol = mono_pairs = 0
    worst = None
    for (N, nform) in ((5, 30), (6, 8)):
        triples = list(itertools.combinations(range(N), 3))
        for t in range(nform):
            dens = (0.15, 0.3, 0.6)[t % 3]
            monos = [m for m in triples if random.random() < dens]
            if not monos: continue
            w = trilinear_from_cubic(N, monos)
            af = [a_frac(N, w, S) for S in range(1 << N)]
            forms += 1
            full = (1 << N) - 1
            for S in range(1 << N):   # MONOTONE on S subset S + one element (enough by transitivity)
                for v in range(N):
                    if not (S >> v) & 1:
                        mono_pairs += 1
                        if af[S] < af[S | (1 << v)]: mono_viol += 1
            for q0 in (Fr(9, 10), Fr(17, 18), Fr(1, 2)):
                f = sum(q0**bin(S).count("1") * (1 - q0)**(N - bin(S).count("1")) * af[S] for S in range(1 << N))
                rhs = af[full] * (1 + 7 * (1 - q0))**N
                if f > rhs: viol += 1
                ratio = float(f / rhs)
                if worst is None or ratio > worst: worst = ratio
    print("T4 corrected 466.3: %d forms x 3 rates, violations of f_T(q0) <= 2^(-arank) (1 + 7(1-q0))^N: %d, max lhs/rhs %.4f; MONOTONE: %d pairs, violations %d"
          % (forms, viol, worst, mono_pairs, mono_viol))

def T5():
    bad = 0
    for s in range(3, 41):
        D = (s // 2) * ((s + 1) // 2)
        mx = max(i * (t - i) for t in range(0, s) for i in range(0, t + 1))  # t = vertices outside K, t <= s - 1
        if mx >= D: bad += 1
    print("T5 PLANTED-REDUCTION degree count, s = 3..40: sets meeting K with >= D free cross edges: %d" % bad)

T1(); T2(); T3(); T4(); T5()
