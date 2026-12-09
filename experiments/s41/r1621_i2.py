"""Round 1621 (R663 / F342): the z part (I2) of C1478 in terms of W = (x^T M_g y)_g in F2^k:
   (I2)  prod over g of P(W_(-g) = 0) <= P(W = 0)^(k-1).
(1) identity check: (I2) in this form equals prod_g P_p(z_g = 0) <= p(0) (random instances).
(2) is positive definiteness enough? random laws on F2^3 with nonnegative Fourier transform (mixtures of uniform
    laws on random subspaces, and general nonnegative-Fourier laws by rejection) tested for (I2).
(3) structure lemma: for fixed x, W is uniform on U_x = {(x^T M_g y)_g : y}; |U_x| >= 2^(#{g : e_g in U_x}) and
    P(W_(-g) = 0 | x) = (1 + [e_g in U_x]) / |U_x|; checked on random instances."""
import random, itertools, sys
sys.path.insert(0, '.')
from r1594_apexfactor import rank2

def law_bilinear(Ms, n, k):
    cnt = {}
    for x in range(1 << n):
        for y in range(1 << n):
            w = 0
            for g in range(k):
                s = 0
                for i in range(n):
                    if x >> i & 1: s ^= bin(Ms[g][i] & y).count('1') & 1
                w |= s << g
            cnt[w] = cnt.get(w, 0) + 1
    tot = 4 ** n
    return {w: c / tot for w, c in cnt.items()}

def i2(P, k):
    p0 = P.get(0, 0.0)
    prod = 1.0
    for g in range(k):
        prod *= sum(v for w, v in P.items() if w & ~(1 << g) == 0)
    return prod, p0 ** (k - 1)

def fourier(P, k):
    return [sum(v * (-1) ** bin(z & w).count('1') for w, v in P.items()) for z in range(1 << k)]

def check1(rng):
    bad = 0
    for _ in range(100):
        n, k = 3, 3
        Ms = [[rng.randrange(1 << n) for _ in range(n)] for _ in range(k)]
        P = law_bilinear(Ms, n, k)
        lhs, rhs = i2(P, k)
        phi = [2.0 ** (-rank2([0] * n if z == 0 else [__import__('functools').reduce(lambda a, b: a ^ b, [Ms[g][i] for g in range(k) if z >> g & 1], 0) for i in range(n)], n)) for z in range(1 << k)]
        S = sum(phi); p = [v / S for v in phi]
        alt_l = 1.0
        for g in range(k): alt_l *= sum(p[z] for z in range(1 << k) if not z >> g & 1)
        same = (lhs <= rhs + 1e-12) == (alt_l <= p[0] + 1e-12)
        bad += not same
    return bad

def check2(rng):
    k = 3; viol_mix = viol_gen = 0; nm = ng = 0
    subspaces = []
    for basis in itertools.product(range(1 << k), repeat=2):
        S = {0}
        for b in basis: S |= {s ^ b for s in S}
        subspaces.append(sorted(S))
    for _ in range(4000):
        r = rng.randint(1, 4); P = {}
        ws = [rng.random() for _ in range(r)]; tw = sum(ws)
        for wt in ws:
            V = rng.choice(subspaces)
            for v in V: P[v] = P.get(v, 0) + wt / tw / len(V)
        lhs, rhs = i2(P, k); nm += 1; viol_mix += lhs > rhs + 1e-12
    worst = None
    for _ in range(20000):
        raw = [rng.random() ** 3 for _ in range(1 << k)]; t = sum(raw); P = {w: raw[w] / t for w in range(1 << k)}
        if min(fourier(P, k)) < -1e-12: continue
        ng += 1; lhs, rhs = i2(P, k)
        if lhs > rhs + 1e-12:
            viol_gen += 1
            if worst is None or lhs / rhs > worst[0]: worst = (lhs / rhs, [round(P[w], 3) for w in range(1 << k)])
    return nm, viol_mix, ng, viol_gen, worst

def check3(rng):
    bad = 0; n, k = 3, 3
    for _ in range(200):
        Ms = [[rng.randrange(1 << n) for _ in range(n)] for _ in range(k)]
        for x in range(1, 1 << n):
            U = set()
            for y in range(1 << n):
                w = 0
                for g in range(k):
                    s = 0
                    for i in range(n):
                        if x >> i & 1: s ^= bin(Ms[g][i] & y).count('1') & 1
                    w |= s << g
                U.add(w)
            N = sum(1 for g in range(k) if (1 << g) in U)
            if len(U) < 2 ** N: bad += 1
            for g in range(k):
                proj = {u & ~(1 << g) for u in U}
                if abs(1 / len(proj) - (1 + ((1 << g) in U)) / len(U)) > 1e-12: bad += 1
    return bad

if __name__ == '__main__':
    rng = random.Random(1621)
    print('(1) equivalence failures', check1(rng), 'of 100')
    nm, vm, ng, vg, worst = check2(rng)
    print('(2) mixtures of subspace-uniform laws:', nm, 'tested,', vm, 'violations; general nonnegative-Fourier laws:', ng, 'tested,', vg, 'violations; worst', worst)
    print('(3) structure lemma failures', check3(rng))
