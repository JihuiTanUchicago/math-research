"""Auditor script, run 119 (2026-12-08): Sections 392.2, 393, 394 of proofs/MILESTONE_B_FILTERS_CLAUDE.md
(R570 corollary 4.7 constants, R571 STS-SIGMA, R572 COSET-BLOCK / RM-EVENT / STS-BIAS). Own code throughout.
Usage: python3 audits/scripts/audit_r1527_r1529_sts.py [W1 ... W7]

W1  m = 4 exhaustive (all 2^15 h): row description of 393.1 against the definition M_h = sum_i h_i C_i;
    sigma_h <= |S| - 1 (S nonempty), = |S| - 1 (|S| odd); exact |bias|^2 against E_h (1 - pi_0)^(sigma_h/2)
    and against the closed bound of 393.3.
W2  sampling m = 5 .. 9: sigma_h - |S| by parity of |S|.
W3  COSET-BLOCK: m = 4 exhaustive over all S and all subgroups of codimension 1, 2, 3 and all pairs of cosets;
    m = 5, 6 sampled.
W4  RM-EVENT at m = 4, 5: exact number of S (0 not in S) meeting every affine subspace of codimension <= r evenly,
    and exact probability against (1 - s)^(D_r - 1).
W5  STS-BIAS: table of 394.4 recomputed; exact check of the theorem at m = 4.
W6  thresholds of 392.2 (write-up 4.7).
W7  even-case reduction of 393.4: dependencies among the rows of S = {t1 on (S - H0) + g : t1 h1 h0 inside S cap H0},
    dimension compared with |S| - sigma_h (m = 4 exhaustive over even S, first odd hyperplane).
"""
import itertools, math, random, sys

P0 = math.exp(-2)


def rank(rows):
    piv = {}
    r = 0
    for v in rows:
        while v:
            hb = v.bit_length() - 1
            if hb in piv:
                v ^= piv[hb]
            else:
                piv[hb] = v
                r += 1
                break
    return r


def consts(p):
    s = 2 * p * (1 - p)
    ps = p * p / (p * p + (1 - p) ** 2)
    pi0 = 2 * ps * (1 - ps)
    return s, pi0


def rows_of(Sm, G):
    """rows j in S of M_h for the STS cubic: columns k != 0, entry h(j + k) (j != k)"""
    S = [g for g in range(1, G) if Sm >> g & 1]
    out = []
    for j in S:
        v = 0
        for g in S:
            if g != j:
                v |= 1 << (j ^ g)
        out.append(v)
    return S, out


def W1():
    m = 4; G = 16; N = 15
    lines = sorted({tuple(sorted((a, b, a ^ b))) for a in range(1, G) for b in range(1, G) if a != b})
    assert len(lines) == 35
    # definition check on random h
    rng = random.Random(1)
    bad = 0
    for _ in range(300):
        Sm = rng.randrange(1 << G) & ~1
        rows = [0] * G
        for (a, b, c) in lines:
            for i, x, y in ((a, b, c), (b, a, c), (c, a, b)):
                if Sm >> i & 1:
                    rows[x] ^= 1 << y
                    rows[y] ^= 1 << x
        S, R = rows_of(Sm, G)
        if [rows[j] for j in S] != R:
            bad += 1
    print("W1 row description of 393.1 vs definition, 300 random h: mismatches = %d" % bad)
    sig = {}
    v1 = v2 = 0
    mineven = 0
    for Sm in range(0, 1 << G, 2):
        S, R = rows_of(Sm, G)
        r = rank(R)
        sig[Sm] = (len(S), r)
        if S and r > len(S) - 1:
            v1 += 1
        if len(S) % 2 == 1 and r != len(S) - 1:
            v2 += 1
        if len(S) % 2 == 0 and S:
            mineven = min(mineven, r - len(S))
    print("W1 m = 4, all 2^15 h: violations of sigma <= |S| - 1: %d; of sigma = |S| - 1 for odd |S|: %d;"
          " min sigma - |S| over even nonempty S: %d" % (v1, v2, mineven))
    masks = [(1 << a) | (1 << b) | (1 << c) for a, b, c in lines]
    val = []
    for x in range(0, 1 << G, 2):
        v = 0
        for mk in masks:
            if x & mk == mk:
                v ^= 1
        val.append(v)
    for p in (P0, 0.1, 0.25):
        s, pi0 = consts(p)
        bias = 0.0
        for i, x in enumerate(range(0, 1 << G, 2)):
            k = bin(x).count('1')
            bias += p ** k * (1 - p) ** (N - k) * (1 - 2 * val[i])
        E = sum(s ** k * (1 - s) ** (N - k) * (1 - pi0) ** (r / 2) for (k, r) in sig.values())
        c = math.sqrt(1 - pi0)
        closed = (1 + (1 - 2 * s) ** N) / 2 + ((1 - s + s * c) ** N - (1 - s - s * c) ** N) / (2 * c)
        print("W1 p = %.4f: |bias|^2 = %.4f <= E_h (1 - pi_0)^(sigma/2) = %.4f <= closed bound of 393.3 = %.4f"
              % (p, bias * bias, E, closed))


def W2():
    rng = random.Random(2)
    s, pi0 = consts(P0)
    for m, T in ((5, 400), (6, 400), (7, 300), (8, 200), (9, 60)):
        G = 1 << m
        mo = me = 0; viol = 0; tot = 0.0; cnt = 0; evenhist = {}
        for _ in range(T):
            Sm = 0
            for g in range(1, G):
                if rng.random() < s:
                    Sm |= 1 << g
            S, R = rows_of(Sm, G)
            if not S:
                continue
            d = rank(R) - len(S)
            if len(S) % 2:
                mo = min(mo, d)
                if d != -1:
                    viol += 1
            else:
                me = min(me, d)
                evenhist[d] = evenhist.get(d, 0) + 1
            if d > -1:
                viol += 1
            tot += (len(S) + d) / len(S); cnt += 1
        print("W2 m = %d, %d samples: odd |S|: sigma - |S| = -1 always: %s; even |S|: histogram of sigma - |S|: %s;"
              " mean sigma/|S| = %.4f" % (m, T, viol == 0, sorted(evenhist.items()), tot / cnt))


def subgroups(m, codim):
    """all subgroups of F2^m of given codimension, as (bitmask of elements)"""
    G = 1 << m
    out = set()
    for fs in itertools.combinations(range(1, G), codim):
        # functionals fs must be independent
        if rank(list(fs)) < codim:
            continue
        mask = 0
        for g in range(G):
            if all(bin(g & f).count('1') % 2 == 0 for f in fs):
                mask |= 1 << g
        out.add(mask)
    return sorted(out)


def cosets(H, G):
    seen = 0
    out = []
    for g in range(G):
        if not seen >> g & 1:
            c = 0
            for x in range(G):
                if H >> x & 1:
                    c |= 1 << (x ^ g)
            out.append(c)
            seen |= c
    return out


def W3():
    m = 4; G = 16
    subs = []
    for cd in (1, 2, 3):
        for H in subgroups(m, cd):
            subs.append((cd, H, cosets(H, G)))
    print("W3 m = 4: subgroups of codimension 1, 2, 3: %s" % [sum(1 for x in subs if x[0] == cd) for cd in (1, 2, 3)])
    viol = 0; cases = 0; tight = 0
    for Sm in range(2, 1 << G, 2):
        S, R = rows_of(Sm, G)
        r = rank(R)
        for cd, H, cs in subs:
            odd = [c for c in cs if bin(c & Sm).count('1') % 2]
            if not odd:
                continue
            for c0 in cs:
                # best bound: loss 1 only if c0 itself is the only choice of c1
                loss = 1 if all(c1 == c0 for c1 in odd) else 0
                cases += 1
                b = bin(c0 & Sm).count('1') - loss
                if r < b:
                    viol += 1
                if r == b:
                    tight += 1
    print("W3 COSET-BLOCK, m = 4 exhaustive: %d (S, H0, c0) cases, violations = %d, equality in %d" % (cases, viol, tight))
    rng = random.Random(3)
    s, pi0 = consts(P0)
    for m in (5, 6):
        G = 1 << m
        subs = [(1, H, cosets(H, G)) for H in subgroups(m, 1)]
        subs += [(2, H, cosets(H, G)) for H in rng.sample(subgroups(m, 2), 40)]
        viol = 0; cases = 0
        for _ in range(150):
            Sm = 0
            for g in range(1, G):
                if rng.random() < s:
                    Sm |= 1 << g
            S, R = rows_of(Sm, G)
            r = rank(R)
            for cd, H, cs in subs:
                odd = [c for c in cs if bin(c & Sm).count('1') % 2]
                if not odd:
                    continue
                for c0 in cs:
                    loss = 1 if all(c1 == c0 for c1 in odd) else 0
                    cases += 1
                    if r < bin(c0 & Sm).count('1') - loss:
                        viol += 1
        print("W3 COSET-BLOCK, m = %d sampled: %d cases, violations = %d" % (m, cases, viol))


def W4():
    for m in (4, 5):
        G = 1 << m
        s, pi0 = consts(P0)
        for r in (1, 2):
            D = sum(math.comb(m, i) for i in range(r + 1))
            flats = [G and (1 << G) - 1]
            for cd in range(1, r + 1):
                for H in subgroups(m, cd):
                    flats += cosets(H, G)
            # the event is a linear subspace of {S : 0 not in S}: compute its dimension by linear algebra
            # (kernel of the flat-indicator functionals restricted to coordinates 1..G-1)
            rk = rank([f >> 1 for f in flats])
            dim = (G - 1) - rk
            if m == 4:
                cnt = 0; prob = 0.0
                for Sm in range(0, 1 << G, 2):
                    if all(bin(f & Sm).count('1') % 2 == 0 for f in flats):
                        cnt += 1
                        k = bin(Sm).count('1')
                        prob += s ** k * (1 - s) ** (G - 1 - k)
                print("W4 m = 4, r = %d: D_r = %d; event has %d sets (2^%d), codimension %d on the free coordinates;"
                      " probability %.3e <= (1 - s)^(D_r - 1) = %.3e" % (r, D, cnt, dim, rk, prob, (1 - s) ** (D - 1)))
            else:
                print("W4 m = 5, r = %d: D_r = %d; codimension of the event on the free coordinates = %d" % (r, D, rk))


def W5():
    s, pi0 = consts(P0)
    print("W5 table of 394.4 (best r; log2 term 1; log2 term 2; ln bound; ln bound / N^0.77):")
    for m in (10, 12, 16, 20, 24, 30, 40):
        N = 2 ** m - 1
        best = None
        for r in range(1, m):
            D = sum(math.comb(m, i) for i in range(r + 1))
            l1 = (D - 1) * math.log(1 - s)
            l2 = -0.5 * math.log(1 - pi0) + N * math.log1p(-s + s * (1 - pi0) ** (2.0 ** (-r - 1)))
            mx = max(l1, l2)
            lb = mx + math.log(math.exp(l1 - mx) + math.exp(l2 - mx))
            if best is None or lb < best[0]:
                best = (lb, r, l1, l2)
        lb, r, l1, l2 = best
        print("   m = %d: r = %d, %.1f, %.1f, %.4g, %.4f" % (m, r, l1 / math.log(2), l2 / math.log(2), lb, lb / N ** 0.77))
    # exact check at m = 4
    G = 16; N = 15
    E = 0.0
    for Sm in range(0, 1 << G, 2):
        S, R = rows_of(Sm, G)
        E += s ** len(S) * (1 - s) ** (N - len(S)) * (1 - pi0) ** (rank(R) / 2)
    for r in (1, 2, 3):
        D = sum(math.comb(4, i) for i in range(r + 1))
        b = (1 - s) ** (D - 1) + (1 - pi0) ** -0.5 * (1 - s + s * (1 - pi0) ** (2.0 ** (-r - 1))) ** N
        print("W5 m = 4, r = %d: E_h (1 - pi_0)^(sigma/2) = %.4f <= STS-BIAS right side %.4f" % (r, E, b))
    rho = 0.2271
    H = -rho * math.log2(rho) - (1 - rho) * math.log2(1 - rho)
    print("W5 balance: H(0.2271) = %.4f, 1 - rho = %.4f" % (H, 1 - rho))


def W6():
    s, pi0 = consts(P0)
    c3 = 1 - s + s * math.sqrt(1 - pi0)
    print("W6 s = %.6f, pi_0 = %.7f, c_3 = %.6f, ln c_3 = %.6f, 1 - 2p^2 = %.6f" % (s, pi0, c3, math.log(c3), 1 - 2 * P0 * P0))

    def bound(n1):
        a = n1 // 2; mm = a // 2
        return math.sqrt((1 - s) ** mm + c3 ** (n1 - a))
    for eps in (0.1, 0.01):
        n1 = 1
        while not all(bound(x) <= eps for x in range(n1, n1 + 6)):
            n1 += 1
        print("W6 392.2: adv <= %.2f for all n - k >= %d (bound at %d: %.5f, at %d: %.5f); rate %.6f per vertex"
              % (eps, n1, n1 - 1, bound(n1 - 1), n1, bound(n1), -math.log(c3) / 4))


def W7():
    m = 4; G = 16
    hyps = [(H, cosets(H, G)) for H in subgroups(m, 1)]

    def mul(a, b):
        out = 0
        for x in range(G):
            if a >> x & 1:
                for y in range(G):
                    if b >> y & 1:
                        out ^= 1 << (x ^ y)
        return out
    bad = 0; cases = 0; hist = {}
    rng = random.Random(7)
    sample = rng.sample(range(2, 1 << G, 2), 1500)
    for Sm in sample:
        S, R = rows_of(Sm, G)
        if len(S) % 2 or not S:
            continue
        pick = None
        for H, cs in hyps:
            if bin(H & Sm).count('1') % 2:
                pick = (H, cs)
                break
        if pick is None:
            continue
        H, cs = pick
        g = min(x for x in range(G) if not H >> x & 1)
        h0 = Sm & H
        off = Sm & ~H
        h1 = 0
        for x in range(G):
            if off >> x & 1:
                h1 |= 1 << (x ^ g)
        u = mul(h1, h0)
        # t1 ranges over subsets of supp h1 (= (S - H0) + g); condition: t1 * u supported inside h0
        basis = [x for x in range(G) if h1 >> x & 1]
        rowsc = []
        for x in basis:
            img = mul(1 << x, u) & ~h0 & ((1 << G) - 1)
            rowsc.append(img)
        kerdim = len(basis) - rank(rowsc)
        cases += 1
        d = len(S) - rank(R)
        hist[d] = hist.get(d, 0) + 1
        if kerdim != d:
            bad += 1
    print("W7 even-case reduction, m = 4, %d even S with an odd hyperplane: dim{t1} = |S| - sigma_h in all but %d;"
          " histogram of |S| - sigma_h: %s" % (cases, bad, sorted(hist.items())))


if __name__ == "__main__":
    for name in (sys.argv[1:] or ["W1", "W2", "W3", "W4", "W5", "W6", "W7"]):
        globals()[name]()
