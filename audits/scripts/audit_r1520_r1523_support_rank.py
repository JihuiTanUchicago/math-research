"""Second AI audit, run 118, second unit: Sections 384 to 387 of proofs/MILESTONE_B_FILTERS_CLAUDE.md (rounds 1520 to
1523: R563 SUPPORT-RANK, R564 CUBIC-BIAS / PLANT-BIAS / DECOMP, R565 INDUCED-FAMILY, R566 MULTI-STAR).
Independent code, standard library.   python3 audits/scripts/audit_r1520_r1523_support_rank.py   (about 1 minute)
U1 CUBIC-BIAS exact (random polynomials of degree <= 3, N <= 9, several p)
U2 PLANT-BIAS exact for an abstract planted model x OR S_K (random sets S_K), also with the sharper loss |S| (not 2|S|)
U3 sigma_h for x_e Q (<= 1 when h_e = 0) and L1 L2 L3 (<= 2)
U4 INDUCED-FAMILY rank bound on constructed instances, and after a planted substitution
U5 MULTI-STAR rank bound for triangle parity with the centres of 387.2, and after a planted substitution
U6 constants of 386.1
"""
import itertools, math, random
rng = random.Random(1520)


def rank_bits(rows):
    rows = [r for r in rows if r]
    rk = 0
    while rows:
        piv = rows.pop(); rk += 1
        low = piv & -piv
        rows = [r ^ piv for r in rows if r & low] + [r for r in rows if not r & low]
        rows = [r for r in rows if r]
    return rk


def consts(p):
    s = 2 * p * (1 - p); ps = p * p / (p * p + (1 - p) ** 2)
    return s, ps, 2 * ps * (1 - ps)


def sigma(cub, h, N, drop=0):
    """rank of the rows of M_h in supp h; cub = list of 3-sets (tuples); columns in mask 'drop' deleted."""
    M = [0] * N
    for a, b, c in cub:
        for i, j, k in ((a, b, c), (b, a, c), (c, a, b)):
            if h >> i & 1:
                M[j] ^= 1 << k; M[k] ^= 1 << j
    return rank_bits([M[i] & ~drop for i in range(N) if h >> i & 1])


def ev(poly, x):
    v = 0
    for m in poly:
        if x & m == m:
            v ^= 1
    return v


def wt(x, N, p):
    k = bin(x).count("1")
    return p ** k * (1 - p) ** (N - k)


def rand_poly(N, nc, nq):
    cub = set()
    while len(cub) < nc:
        cub.add(tuple(sorted(rng.sample(range(N), 3))))
    cub = sorted(cub)
    poly = [sum(1 << i for i in t) for t in cub]
    poly += [sum(1 << i for i in rng.sample(range(N), 2)) for _ in range(nq)] + [1 << rng.randrange(N) for _ in range(2)]
    return cub, poly


def u1_u2():
    worst = 0.0; v1 = 0; v2 = 0; v2s = 0; worst2 = 0.0; n1 = n2 = 0
    for _ in range(60):
        N = rng.randint(6, 9)
        p = rng.choice((math.exp(-2), 0.05, 0.25, 0.5, 0.4))
        s, ps, pi0 = consts(p)
        cub, poly = rand_poly(N, rng.randint(1, 3 * N), rng.randint(0, N))
        sig = [sigma(cub, h, N) for h in range(1 << N)]
        A = sum(wt(h, N, s) * (1 - pi0) ** (sig[h] / 2) for h in range(1 << N))
        bias = sum(wt(x, N, p) * (-1 if ev(poly, x) else 1) for x in range(1 << N))
        n1 += 1; v1 += bias * bias > A + 1e-12; worst = max(worst, bias * bias / A)
        # planted model: K uniform among a few sets S_K
        sets = [sum(1 << i for i in rng.sample(range(N), rng.randint(1, 3))) for _ in range(4)]
        pl = 0.0; rhs = math.sqrt(A); rhs_sharp = math.sqrt(A)
        for Sm in sets:
            c = bin(Sm).count("1")
            pl += sum(wt(x, N, p) * (-1 if ev(poly, x | Sm) else 1) for x in range(1 << N)) / len(sets)
            num = num_s = den = 0.0
            for h in range(1 << N):
                if h & Sm:
                    continue
                w = wt(h, N, s); den += w
                num += w * (1 - pi0) ** (max(sig[h] - 2 * c, 0) / 2)
                num_s += w * (1 - pi0) ** (max(sig[h] - c, 0) / 2)
                # the true support rank of P_K is at least sigma_h(P) - |S|
                cubK = [t for t in cub if not any(Sm >> i & 1 for i in t)]
                assert sigma(cubK, h, N) >= sig[h] - c
            rhs += math.sqrt(num / den) / len(sets); rhs_sharp += math.sqrt(num_s / den) / len(sets)
        adv = abs(pl - bias) / 2
        n2 += 1; v2 += adv > rhs / 2 + 1e-12; v2s += adv > rhs_sharp / 2 + 1e-12; worst2 = max(worst2, adv / (rhs_sharp / 2))
    print("U1 CUBIC-BIAS: %d violations in %d polynomials; max ratio |bias|^2 / bound = %.4f" % (v1, n1, worst))
    print("U2 PLANT-BIAS: %d violations in %d (loss 2|S|), %d with loss |S|; max ratio adv / sharper bound = %.4f; sigma(P_K) >= sigma(P) - |S| held in all cases" % (v2, n2, v2s, worst2))


def u3():
    N = 30; mx1 = 0; mx3 = 0; mxe = 0
    for _ in range(40):
        quad = [tuple(rng.sample(range(1, N), 2)) for _ in range(120)]
        cub = {}
        for a, b in quad:
            t = tuple(sorted((0, a, b))); cub[t] = cub.get(t, 0) ^ 1
        cubl = [t for t, v in cub.items() if v]
        h = rng.getrandbits(N)
        if h & 1:
            mxe = max(mxe, sigma(cubl, h, N))
        else:
            mx1 = max(mx1, sigma(cubl, h, N))
        blocks = [range(0, 6), range(6, 12), range(12, 18)]
        prod = [(a, b, c) for a in blocks[0] for b in blocks[1] for c in blocks[2]]
        mx3 = max(mx3, sigma(prod, rng.getrandbits(N), N))
    print("U3 max sigma_h: x_0 Q with h_0 = 0: %d (text says the rows vanish; in fact rank <= 1); with h_0 = 1: %d; L1 L2 L3: %d (<= 2)" % (mx1, mxe, mx3))


def u4():
    viol = 0; cases = 0
    for _ in range(200):
        t = rng.randint(2, 8); N = 3 * t + rng.randint(4, 12)
        fam = [(3 * l, 3 * l + 1, 3 * l + 2) for l in range(t)]
        extra = set()
        for _ in range(rng.randint(0, 40)):
            out = rng.sample(range(3 * t, N), 3)
            if rng.random() < 0.6:
                out[0] = rng.randrange(3 * t)      # exactly one family vertex: allowed by (a), (b)
            extra.add(tuple(sorted(out)))
        cub = fam + sorted(extra)
        for _ in range(5):
            h = sum(1 << i for i in range(N) if rng.random() < 0.3)
            cnt = sum(1 for m in fam if sum(h >> i & 1 for i in m) >= 2)
            cases += 1; viol += sigma(cub, h, N) < cnt
            # planted substitution on a random set S: monomials meeting S leave the cubic part, h = 0 on S
            Sm = sum(1 << i for i in rng.sample(range(N), 3)); h2 = h & ~Sm
            cubK = [m for m in cub if not any(Sm >> i & 1 for i in m)]
            cnt2 = sum(1 for m in fam if not any(Sm >> i & 1 for i in m) and sum(h2 >> i & 1 for i in m) >= 2)
            viol += sigma(cubK, h2, N, drop=Sm) < cnt2
    print("U4 INDUCED-FAMILY: %d violations in %d (h, P) and their planted substitutions" % (viol, cases))


def u5():
    viol = 0; cases = 0
    for n in (8, 12, 16):
        E = list(itertools.combinations(range(n), 2)); idx = {e: i for i, e in enumerate(E)}
        ed = lambda a, b: idx[(min(a, b), max(a, b))]
        N = len(E)
        tri = [tuple(sorted((ed(a, b), ed(a, c), ed(b, c)))) for a, b, c in itertools.combinations(range(n), 3)]
        A = list(range(n // 2)); B = list(range(n // 2, n))
        centres = [(A[2 * i], A[2 * i + 1]) for i in range(len(A) // 2)]
        for _ in range(40):
            h = sum(1 << i for i in range(N) if rng.random() < 0.234)
            K = rng.sample(range(n), 3) if rng.random() < 0.5 else []
            EK = sum(1 << ed(a, b) for a, b in itertools.combinations(K, 2))
            h &= ~EK
            cub = [t for t in tri if not any(EK >> i & 1 for i in t)]
            alive = [(x, y) for x, y in centres if not EK >> ed(x, y) & 1]
            first = next(((x, y) for x, y in alive if h >> ed(x, y) & 1), None)
            cases += 1
            if first is None:
                continue
            x, y = first
            cnt = sum(1 for z in B if not (EK >> ed(x, z) & 1 or EK >> ed(y, z) & 1) and h >> ed(x, z) & 1)
            viol += sigma(cub, h, N, drop=EK) < cnt
    print("U5 MULTI-STAR on triangle parity (centres x_i y_i in A, stars through B; half of the cases after a planted substitution, k = 3): %d violations in %d" % (viol, cases))


def u6():
    s, ps, pi0 = consts(math.exp(-2))
    q2 = 3 * s * s * (1 - s) + s ** 3
    base = 1 - q2 * (1 - math.sqrt(1 - pi0))
    print("U6 q_2 = %.5f, base = %.6f, -ln base = %.6f (text: 0.1387, 0.99672, 0.00329); (1 - s)^(-1) = exp(%.4f); -ln(1 - pi_0)/2 = %.5f" % (q2, base, -math.log(base), -math.log(1 - s), -math.log(1 - pi0) / 2))


if __name__ == "__main__":
    u1_u2(); u3(); u4(); u5(); u6()
