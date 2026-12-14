#!/usr/bin/env python3
"""Audit run 216, write-up Section 20 (independent tests; standard library only).
(a) 20.1: E_S bias(T; S^k) <= bias(T)^(a^k), a = log2(1/(1-q/(2k))), and the one-mode lemma, exact.
(b) 20.3: per-frequency bound of LINEAR-MOD with c = 4, and TV <= (1/2) sum_t, exact on K_n, small n.
(c) 20.4: third derivative of i^Q, bias(T_Q) = E_h 2^(-rank L_h), 0.2284 rank A <= arank <= 3 rank A.
(d) 20.5: third derivative of e(C/2 + Q/4 + L/8) = (-1)^(T_C + T_Q + T_L)."""
import itertools, math, random, cmath
random.seed(216)

def rank2(rows):
    rows = list(rows); r = 0
    while rows:
        p = rows.pop()
        if p:
            r += 1; low = p & -p
            rows = [x ^ p if x & low else x for x in rows]
    return r

# ---------- (a)
def bias_box(ent, k, sets):
    """bias of the k-linear form with nonzero entries ent on sets[0] x ... x sets[k-1] (bitmasks)."""
    subs = []
    for m in range(k - 1):
        S = sets[m]; s = S; lst = []
        while True:
            lst.append(s)
            if s == 0: break
            s = (s - 1) & S
        subs.append(lst)
    cnt = 0; tot = 0
    for xs in itertools.product(*subs):
        tot += 1; out = 0
        for e in ent:
            if (sets[k-1] >> e[-1]) & 1 and all((xs[m] >> e[m]) & 1 for m in range(k - 1)):
                out ^= 1 << e[-1]
        cnt += (out == 0)
    return cnt / tot

fails = cases = 0; worst = 1e9
for k, N in [(2, 5), (3, 3), (3, 4), (4, 3)]:
    allidx = list(itertools.product(range(N), repeat=k))
    for dens in [0.15, 0.4, 'diag', 'sym']:
        for rep in range(2):
            if dens == 'diag': ent = [tuple([i] * k) for i in range(N)]
            elif dens == 'sym':
                ent = set()
                for c in itertools.combinations_with_replacement(range(N), k):
                    if random.random() < 0.4: ent |= set(itertools.permutations(c))
                ent = list(ent)
            else: ent = [e for e in allidx if random.random() < dens]
            full = (1 << N) - 1
            b0 = bias_box(ent, k, [full] * k)
            bS = {S: bias_box(ent, k, [S] * k) for S in range(1 << N)}
            bL = {S: bias_box(ent, k, [full] * (k - 1) + [S]) for S in range(1 << N)}
            for q in [0.3, 0.7, 1.0]:
                w = lambda S: q ** bin(S).count('1') * (1 - q) ** (N - bin(S).count('1'))
                a = math.log2(1 / (1 - q / (2 * k))); a1 = math.log2(1 / (1 - q / 2))
                lhs = sum(w(S) * bS[S] for S in bS); rhs = b0 ** (a ** k)
                l1 = sum(w(S) * bL[S] for S in bL); r1 = b0 ** a1
                cases += 1
                if lhs > rhs + 1e-12 or l1 > r1 + 1e-12: fails += 1
                worst = min(worst, rhs - lhs, r1 - l1)
print("(a) inheritance and one-mode lemma: cases %d, failures %d, smallest slack %.4f" % (cases, fails, worst))

# ---------- (b)
fails = cases = 0; maxratio = 0; tvfail = 0
for n, k in [(7, 2), (8, 3), (9, 3)]:
    edges = list(itertools.combinations(range(n), 2)); idx = {e: i for i, e in enumerate(edges)}
    Ks = list(itertools.combinations(range(n), k)); ck = k * (k - 1) // 2
    for M in [2, 4, 8]:
        for sparsity in [0.1, 0.5, 1.0]:
            c = [random.randrange(1, M) if random.random() < sparsity else 0 for _ in edges]
            for p in [0.25, 0.5]:
                w = cmath.exp(2j * math.pi / M); tot = 0
                for t in range(1, M):
                    fac = [1 - p + p * w ** (t * ce) for ce in c]
                    null = 1
                    for f in fac: null *= f
                    avg = 0
                    for K in Ks:
                        EK = {idx[e] for e in itertools.combinations(K, 2)}; v = 1
                        for i, f in enumerate(fac): v *= (w ** (t * c[i]) if i in EK else f)
                        avg += v
                    avg /= len(Ks)
                    At = sum(1 for ce in c if (t * ce) % M)
                    bound = 2 * min(At * ck / len(edges), math.exp(-4 * p * (At - ck) / M ** 2)) if At else 0
                    d = abs(null - avg); tot += d; cases += 1
                    if d > bound + 1e-12: fails += 1
                    if bound > 0: maxratio = max(maxratio, d / bound)
                # exact laws
                def law(forced):
                    dist = [0.0] * M; dist[0] = 1.0
                    for i, ce in enumerate(c):
                        nd = [0.0] * M
                        for s in range(M):
                            if i in forced: nd[(s + ce) % M] += dist[s]
                            else:
                                nd[s] += (1 - p) * dist[s]; nd[(s + ce) % M] += p * dist[s]
                        dist = nd
                    return dist
                d0 = law(set()); d1 = [0.0] * M
                for K in Ks:
                    dk = law({idx[e] for e in itertools.combinations(K, 2)})
                    d1 = [x + y / len(Ks) for x, y in zip(d1, dk)]
                tv = 0.5 * sum(abs(x - y) for x, y in zip(d0, d1))
                if tv > 0.5 * tot + 1e-12: tvfail += 1
print("(b) LINEAR-MOD per frequency (c = 4): cases %d, failures %d, max ratio %.3f; TV <= half sum: failures %d" % (cases, fails, maxratio, tvfail))

# ---------- (c), (d)
def phase(C, Q, Lc, x, N):
    """value in Z/8 of 4 C(x) + 2 Q(x) + L(x), x a bitmask"""
    v = 0
    for (a, b, c) in C:
        if (x >> a) & (x >> b) & (x >> c) & 1: v += 4
    for (a, b), co in Q.items():
        if (x >> a) & (x >> b) & 1: v += 2 * co
    for a in range(N):
        if (x >> a) & 1: v += Lc[a]
    return v % 8

def third_ok(C, Q, Lc, N):
    val = [phase(C, Q, Lc, x, N) for x in range(1 << N)]
    A = [[(Q.get((min(e, f), max(e, f)), 0) & 1) if e != f else 0 for f in range(N)] for e in range(N)]
    bad = 0
    for h in range(1 << N):
        for g in range(1 << N):
            for k in range(1 << N):
                t = 0
                for (a, b, c) in C:
                    for (u, v, z) in itertools.permutations((a, b, c)):
                        t ^= (h >> u) & (g >> v) & (k >> z) & 1
                for e in range(N):
                    for f in range(N):
                        if A[e][f]:
                            t ^= ((h >> e) & (g >> e) & (k >> f) & 1) ^ ((h >> e) & (k >> e) & (g >> f) & 1) ^ ((g >> e) & (k >> e) & (h >> f) & 1)
                    if Lc[e] & 1: t ^= (h >> e) & (g >> e) & (k >> e) & 1
                for x in (0, random.randrange(1 << N), (1 << N) - 1):
                    s = 0
                    for m in range(8):
                        y = x ^ (h if m & 1 else 0) ^ (g if m & 2 else 0) ^ (k if m & 4 else 0)
                        s += val[y] if bin(m).count('1') % 2 == 1 else -val[y]
                    if s % 8 != 4 * t: bad += 1
    return bad

bad = 0; nf = 0
for N in [3, 4]:
    for rep in range(4):
        C = [c for c in itertools.combinations(range(N), 3) if random.random() < 0.5] if rep % 2 else []
        Q = {pq: random.randrange(4) for pq in itertools.combinations(range(N), 2)}
        Lc = [random.randrange(8) if rep >= 1 else 2 * random.randrange(4) for _ in range(N)]
        bad += third_ok(C, Q, Lc, N); nf += 1
print("(c),(d) third derivative of e(C/2 + Q/4 + L/8) equals (-1)^(T_C + T_Q + T_L): %d phases, mismatches %d" % (nf, bad))

c0 = math.log2(2 / (1 + 2 ** -0.5)); fails = cases = 0; lo = 9; hi = 0; wfail = 0
for N in range(3, 10):
    for rep in range(12):
        dens = random.choice([0.2, 0.5, 0.8])
        A = [0] * N
        for e, f in itertools.combinations(range(N), 2):
            if random.random() < dens: A[e] |= 1 << f; A[f] |= 1 << e
        if rep == 0: A = [((1 << N) - 1) ^ (1 << e) for e in range(N)]          # clique
        if rep == 1: A = [((1 << N) - 2) if e == 0 else 1 for e in range(N)]     # star
        r = rank2(A)
        if r == 0: continue
        tot = 0.0
        for h in range(1 << N):
            Ah = 0
            for e in range(N):
                if bin(A[e] & h).count('1') & 1: Ah |= 1 << e
            rows = []
            for e in range(N):
                row = 0
                for f in range(N):
                    if f != e and (A[e] >> f) & 1 and ((h >> e) ^ (h >> f)) & 1: row |= 1 << f
                if (Ah >> e) & 1: row |= 1 << e
                rows.append(row)
            rk = rank2(rows)
            if 2 * rk < bin(Ah).count('1'): wfail += 1
            tot += 2.0 ** (-rk)
        ar = -math.log2(tot / (1 << N)); cases += 1
        if ar < c0 * r - 1e-9 or ar > 3 * r + 1e-9: fails += 1
        lo = min(lo, ar / r); hi = max(hi, ar / r)
print("(c) c0 = %.4f; graphs %d, failures of c0 rank A <= arank(T_Q) <= 3 rank A: %d; arank/rank in [%.3f, %.3f]; rank L_h >= wt(Ah)/2 failures %d" % (c0, cases, fails, lo, hi, wfail))
