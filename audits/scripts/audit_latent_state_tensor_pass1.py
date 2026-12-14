#!/usr/bin/env python3
"""Second AI audit, run 226: proofs/CLIQUE_LATENT_STATE_TENSOR_BARRIERS_CHATGPT.md (round 12)
T1 Section 1: fiber identity NOT B_i = [sum_{j != i} B_j >= a] on r = a; H_a monotone and equal to F on the fiber;
   D_a monotone; F = sum_a D_a - sum_{a>=1} C_a pointwise (random overlapping monotone A_i, B_i, monotone h)
T2 Section 1, general h: the same with rank sum_i (A_i + B_i), both polarities, 2l cuts
T3 Section 2: three-state label identity z_i = positive label; orders of magnitude of the two failure probabilities
T4 Section 3: formula (1) in exact arithmetic on random product measures; <nu, F> = sum_z (-1)^(d-|z|) h(z);
   |.| <= C_d for ALL monotone h, d <= 5; both parities contain a binomial >= C_d/2; objective bound 2/prod a_i
Standard library only.  Usage: python3 audits/scripts/audit_latent_state_tensor_pass1.py
"""
import itertools, math, random
from fractions import Fraction as Fr
from math import comb

rnd = random.Random(2026121405)


def rand_monotone(n, terms=None, width=None):
    """truth table (list over 0..2^n-1) of a random monotone DNF"""
    terms = rnd.randint(1, 4) if terms is None else terms
    ms = [sum(1 << i for i in rnd.sample(range(n), rnd.randint(1, min(n, 3)) if width is None else width)) for _ in range(terms)]
    return [int(any(x & m == m for m in ms)) for x in range(1 << n)]


def is_monotone(tt, n):
    return all(tt[x] <= tt[x | 1 << i] for x in range(1 << n) for i in range(n))


def all_monotone(d):
    """all monotone Boolean functions on d inputs as truth tables (tuple over 0..2^d-1)"""
    if d == 0:
        return [(0,), (1,)]
    prev = all_monotone(d - 1)
    return [f0 + f1 for f0 in prev for f1 in prev if all(a <= c for a, c in zip(f0, f1))]


def T1_T2():
    n = 6
    N = 1 << n
    cases = 0
    for trial in range(300):
        l = rnd.randint(1, 4)
        A = [rand_monotone(n) for _ in range(l)]
        B = [rand_monotone(n) for _ in range(l)]
        if trial % 7 == 0:
            B[0] = [0] * N                       # degenerate cuts are allowed
        if trial % 11 == 0:
            A[0] = [1] * N
        hm = rnd.choice(all_monotone(l))         # monotone outer function
        hg = tuple(rnd.randint(0, 1) for _ in range(1 << l))   # general outer function
        z = [[A[i][x] & (1 - B[i][x]) for x in range(N)] for i in range(l)]
        code = [sum(z[i][x] << i for i in range(l)) for x in range(N)]
        # ---- monotone h, rank r = sum B_i
        F = [hm[code[x]] for x in range(N)]
        r = [sum(B[i][x] for i in range(l)) for x in range(N)]
        C = [[int(r[x] >= a) for x in range(N)] for a in range(l + 2)]
        tot = [0] * N
        for a in range(l + 1):
            notB = [[int(r[x] - B[i][x] >= a) for x in range(N)] for i in range(l)]
            for x in range(N):
                if r[x] == a:
                    assert all(notB[i][x] == 1 - B[i][x] for i in range(l))
            H = [hm[sum((A[i][x] & notB[i][x]) << i for i in range(l))] for x in range(N)]
            assert is_monotone(H, n) and all(H[x] == F[x] for x in range(N) if r[x] == a)
            D = [C[a + 1][x] | (C[a][x] & H[x]) for x in range(N)]
            assert is_monotone(D, n)
            for x in range(N):
                tot[x] += D[x] - (C[a][x] if a >= 1 else 0)
        assert tot == F
        # ---- general h, rank r2 = sum (A_i + B_i), both polarities
        F2 = [hg[code[x]] for x in range(N)]
        fam = A + B
        r2 = [sum(f[x] for f in fam) for x in range(N)]
        C2 = [[int(r2[x] >= a) for x in range(N)] for a in range(2 * l + 2)]
        tot = [0] * N
        for a in range(2 * l + 1):
            neg = [[int(r2[x] - f[x] >= a) for x in range(N)] for f in fam]      # monotone stand-in for NOT f
            zp = [[A[i][x] & neg[l + i][x] for x in range(N)] for i in range(l)]  # z_i
            zn = [[neg[i][x] | B[i][x] for x in range(N)] for i in range(l)]      # NOT z_i
            # h as a monotone function of (z, NOT z): OR over accepted inputs of the corresponding minterm
            H = [int(any(hg[c] and all((zp[i][x] if c >> i & 1 else zn[i][x]) for i in range(l))
                         for c in range(1 << l))) for x in range(N)]
            assert is_monotone(H, n) and all(H[x] == F2[x] for x in range(N) if r2[x] == a)
            D = [C2[a + 1][x] | (C2[a][x] & H[x]) for x in range(N)]
            assert is_monotone(D, n)
            for x in range(N):
                tot[x] += D[x] - (C2[a][x] if a >= 1 else 0)
        assert tot == F2
        cases += 1
    print(f"T1 Section 1: fiber identity, monotone H_a, D_a and F = sum D_a - sum C_a on {cases} random overlapping "
          f"systems (n = 6, l <= 4), endpoints a = 0, l and degenerate cuts included")
    print(f"T2 Section 1, general h: the same identity with rank sum (A_i + B_i), both polarities, at most 2l cuts: OK")


def T3():
    # labels on the three promised local states (weights only matter)
    for bcut in range(1, 30):
        for wgt, state in [(0, "empty"), (0, "neg")] + [(x, "pos") for x in range(1, bcut + 1)] + \
                          [(x, "neg") for x in range(bcut + 1, bcut + 10)]:
            Ai, Bi = int(wgt > 0), int(wgt > bcut)
            assert (Ai & (1 - Bi)) == int(state == "pos")
    # orders of magnitude, eta = 0.1, L = log2 m
    eta = 0.1
    rows = []
    for e in (6, 8, 12, 16, 20):
        L = 2.0 ** e
        R = math.ceil(L ** (2.5 + 3 * eta)); al = math.ceil(L ** (1 + eta)); k = math.ceil(L ** (1.5 + eta))
        log2p = -2 * math.log2(R) / (al - 1)
        first_moment = k * math.log2(R) + comb(k, 2) * log2p            # log2 of R^k p^binom(k,2)
        # Pr[weight <= binom(k,2)] <= binom(Nn, K2) (1-p)^(Nn-K2), Nn = binom(R,2)
        Nn, K2 = comb(R, 2), comb(k, 2)
        log2_1mp = math.log2(-math.expm1(log2p * math.log(2)))
        lowweight = K2 * math.log2(math.e * Nn / K2) + (Nn - K2) * log2_1mp
        assert first_moment < -L * e and lowweight < -0.4 * R * R       # both are m^(-omega(1))
        assert K2 < Nn * (2 ** log2p) / 2                                 # cutoff far below the mean weight
        rows.append((e, round(first_moment / L, 1), round(lowweight / (R * R), 2)))
    print("T3 Section 2: label identity on the three states; (log2 L, log2 Pr[k-clique] / L, log2 Pr[low weight] / R^2) =", rows)


def T4():
    cases = 0
    for trial in range(120):
        d = rnd.randint(2, 4)
        nb = 2                                               # bits per block
        blocks = []
        for i in range(d):
            hi = rand_monotone(nb, terms=1, width=rnd.randint(1, 2))   # nonconstant monotone label
            gi = rand_monotone(nb)
            ones = [x for x in range(1 << nb) if hi[x]]
            zeros = [x for x in range(1 << nb) if not hi[x]]

            def law(sup):
                wts = [rnd.randint(0, 5) for _ in sup]
                if sum(wts) == 0:
                    wts[0] = 1
                return {x: Fr(wt, sum(wts)) for x, wt in zip(sup, wts)}
            P, Nl = law(ones), law(zeros)
            nu = {x: P.get(x, 0) - Nl.get(x, 0) for x in range(1 << nb)}
            a = sum(Nl[x] * gi[x] for x in Nl) - sum(P[x] * gi[x] for x in P)   # any sign: (1) is an identity
            blocks.append((hi, gi, nu, a))
        prod_a = Fr(1)
        for b_ in blocks:
            prod_a *= b_[3]
        hout = rnd.choice(all_monotone(d))
        acc = [Fr(0)] * (d + 1)
        accF = Fr(0)
        for xs in itertools.product(range(1 << nb), repeat=d):
            wgt = Fr(1)
            for i, x in enumerate(xs):
                wgt *= blocks[i][2][x]
            if wgt == 0:
                continue
            s = sum(blocks[i][1][x] for i, x in enumerate(xs))
            for j in range(1, d + 1):
                if s >= j:
                    acc[j] += wgt
            accF += wgt * hout[sum(blocks[i][0][x] << i for i, x in enumerate(xs))]
        for j in range(1, d + 1):
            assert acc[j] == (-1) ** j * comb(d - 1, j - 1) * prod_a
        assert accF == sum((-1) ** (d - bin(zc).count("1")) * hout[zc] for zc in range(1 << d))
        cases += 1
    # |sum_z (-1)^(d-|z|) h(z)| <= C_d for all monotone h; the bound is attained
    stats = []
    for d in range(1, 6):
        Cd = comb(d - 1, (d - 1) // 2)
        sgn = [(-1) ** (d - bin(zc).count("1")) for zc in range(1 << d)]
        fs = all_monotone(d)
        mx = max(abs(sum(s * v for s, v in zip(sgn, f))) for f in fs)
        assert mx == Cd
        stats.append((d, len(fs), Cd))
    for d in range(2, 400):
        Cd = comb(d - 1, (d - 1) // 2)
        for par in (0, 1):
            assert 2 * max(comb(d - 1, j - 1) for j in range(1, d + 1) if j % 2 == par) >= Cd
    # corrected objective: lam <= C_d, gamma >= max positive violation, Z >= gamma + (C_d/2) prod a
    for _ in range(2000):
        d = rnd.randint(2, 12)
        Cd = comb(d - 1, (d - 1) // 2)
        pa = Fr(rnd.randint(1, 100), 100)
        lam = Fr(rnd.randint(0, 100), 100) * Cd
        gamma = Fr(Cd, 2) * pa + Fr(rnd.randint(0, 50), 10)
        Z = gamma + Fr(Cd, 2) * pa
        assert (lam - gamma) / Z <= 2 / pa
    print(f"T4 Section 3: formula (1) and the label formula exact on {cases} random product measures (d <= 4); "
          f"|<nu,F>| <= C_d with equality attained over all monotone h: (d, #monotone, C_d) = {stats}; "
          f"parity claim for 2 <= d < 400; corrected objective <= 2/prod a_i")


if __name__ == "__main__":
    T1_T2(); T3(); T4()
    print("all tests passed")
