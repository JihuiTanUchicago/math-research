#!/usr/bin/env python3
"""Second AI audit, run 166: proofs/SLICE_STRENGTH_FQ_CLAUDE.md rounds 589 to 591 (R115, R116, F042, R117).
Independent of experiments/s22/r589_gr.py and r590_psi.py (not read).

  python3 audits/scripts/audit_slice_strength_fq_r589_591.py ar      R115: zero counts and the two-sided bound
  python3 audits/scripts/audit_slice_strength_fq_r589_591.py psi     R116: V(grad f_H) by brute force from the
                                                                     polynomial, stratum formula, psi, identity
  python3 audits/scripts/audit_slice_strength_fq_r589_591.py f042    F042 examples and K_{n,n}
  python3 audits/scripts/audit_slice_strength_fq_r589_591.py nu      auditor note: psi >= 2 nu
Standard library only."""
import sys, random, itertools, math

def rand_hyper(k, sizes, m, rng):
    """k-uniform k-partite hypergraph: vertices (part, index); m distinct random edges."""
    allE = list(itertools.product(*[range(s) for s in sizes]))
    E = rng.sample(allE, min(m, len(allE)))
    V = sorted({(i, e[i]) for e in E for i in range(k)})       # only vertices in some edge
    idx = {v: j for j, v in enumerate(V)}
    return len(V), [tuple(idx[(i, e[i])] for i in range(k)) for e in E]

def covers(N, E):
    for mask in range(1 << N):
        if all(any(mask >> v & 1 for v in e) for e in E):
            yield mask

def vc(N, E):
    return min(bin(m).count("1") for m in covers(N, E))

def csing(mask, E):
    """number of v in S having an edge e with e cap S = {v}"""
    priv = set()
    for e in E:
        hit = [v for v in set(e) if mask >> v & 1]
        if len(hit) == 1:
            priv.add(hit[0])
    return len(priv)

def psi(N, E):
    return min(bin(m).count("1") + csing(m, E) for m in covers(N, E))

def test_ar(seed):
    rng = random.Random(seed)
    cases = bad = 0
    worst_lo = worst_hi = None
    for trial in range(400):
        k = rng.choice([2, 3, 4])
        sizes = [rng.choice([1, 2, 3]) for _ in range(k)]
        N, E = rand_hyper(k, sizes, rng.randint(1, 6), rng)
        if N > 9: continue
        tau = vc(N, E)
        for q in (2, 3, 5):
            if q ** N > 400000: continue
            # brute force: x in F_q^N with T(x, .) = 0, i.e. every coefficient prod_{v in e} x_v = 0 mod q
            cnt = 0
            for x in itertools.product(range(q), repeat=N):
                ok = True
                for e in E:
                    p = 1
                    for v in e: p = p * x[v] % q
                    if p: ok = False; break
                cnt += ok
            formula = sum((q - 1) ** (N - bin(m).count("1")) for m in covers(N, E))
            ar = N - math.log(cnt, q)
            lo = tau - N * math.log(2, q); hi = tau + N * math.log(q / (q - 1), q)
            hi2 = tau + (N - tau) * math.log(q / (q - 1), q)
            cases += 1
            if cnt != formula or ar < lo - 1e-9 or ar > hi2 + 1e-9 or hi2 > hi + 1e-9:
                bad += 1; print("VIOLATION", k, N, E, q, cnt, formula, ar, lo, hi)
            if worst_lo is None or ar - tau < worst_lo: worst_lo = ar - tau
            if worst_hi is None or ar - tau > worst_hi: worst_hi = ar - tau
    print("ar: %d (hypergraph, q) cases, count != formula or bound violated: %d; AR - VC ranged in [%.3f, %.3f]"
          % (cases, bad, worst_lo, worst_hi))
    # q >= 2^N: |AR - VC| <= 1 (formula only; exact integers)
    viol = tot = 0
    for trial in range(300):
        k = rng.choice([2, 3, 4]); sizes = [rng.choice([2, 3, 4]) for _ in range(k)]
        N, E = rand_hyper(k, sizes, rng.randint(1, 10), rng)
        tau = vc(N, E); q = 1 << N
        Z = sum((q - 1) ** (N - bin(m).count("1")) for m in covers(N, E))
        # VC - 1 <= N - log_q Z <= VC + 1  <=>  q^(N-VC-1) <= Z <= q^(N-VC+1)
        tot += 1
        if not (q ** (N - tau - 1) <= Z <= q ** (N - tau + 1)): viol += 1
    print("ar: q = 2^N: %d instances, |AR_q - VC| <= 1 violated: %d" % (tot, viol))

# ---------- polynomials over F_p as dict {exponent tuple: coeff}
def padd(a, b, p):
    r = dict(a)
    for m, c in b.items():
        r[m] = (r.get(m, 0) + c) % p
        if r[m] == 0: del r[m]
    return r
def pmul(a, b, p):
    r = {}
    for m1, c1 in a.items():
        for m2, c2 in b.items():
            m = tuple(x + y for x, y in zip(m1, m2))
            r[m] = (r.get(m, 0) + c1 * c2) % p
    return {m: c for m, c in r.items() if c}
def pdiff(a, i, p):
    r = {}
    for m, c in a.items():
        if m[i]:
            mm = list(m); mm[i] -= 1
            cc = c * m[i] % p
            if cc: r[tuple(mm)] = cc
    return r
def peval(a, x, p):
    s = 0
    for m, c in a.items():
        t = c
        for xi, ei in zip(x, m):
            if ei: t = t * pow(xi, ei, p) % p
        s += t
    return s % p

def f_H(N, E, p):
    n = N + len(E)
    f = {}
    for j, e in enumerate(E):
        m = [0] * n
        for v in e: m[v] += 1
        m[N + j] += 1
        f[tuple(m)] = 1
    return f, n

def nu(E):
    """matching number by brute force"""
    best = 0
    for r in range(len(E), 0, -1):
        for sub in itertools.combinations(E, r):
            vs = [v for e in sub for v in e]
            if len(vs) == len(set(vs)): return r
    return 0

def test_nu(seed):
    """auditor note: psi(H) >= 2 nu(H) for every hypergraph (each edge of a matching contributes 2)"""
    rng = random.Random(seed); tot = bad = strict = 0
    for trial in range(400):
        k = rng.choice([2, 3, 4]); N = rng.randint(k, 8)
        allE = list(itertools.combinations(range(N), k))
        E = rng.sample(allE, min(len(allE), rng.randint(1, 7)))
        ps, t, n = psi(N, E), vc(N, E), nu(E)
        tot += 1
        if ps < 2 * n or ps < t or ps > 2 * t: bad += 1; print("VIOLATION", N, E, ps, t, n)
        if ps < 2 * t: strict += 1
    print("nu: %d random k-uniform hypergraphs (not partite), max(VC, 2 nu) <= psi <= 2 VC violated: %d; "
          "psi < 2 VC in %d of them" % (tot, bad, strict))

def test_psi(seed):
    rng = random.Random(seed)
    cases = bad = 0; stats = {}
    for trial in range(60):
        k = rng.choice([2, 3, 4])
        sizes = [rng.choice([1, 2, 2, 3]) for _ in range(k)]
        N, E = rand_hyper(k, sizes, rng.randint(1, 5), rng)
        for p in (2, 3, 5):
            f, n = f_H(N, E, p)
            if p ** n > 300000: continue
            grads = [pdiff(f, i, p) for i in range(n)]
            cnt = sum(all(peval(g, x, p) == 0 for g in grads) for x in itertools.product(range(p), repeat=n))
            formula = sum((p - 1) ** (N - bin(m).count("1")) * p ** (len(E) - csing(m, E)) for m in covers(N, E))
            ps = psi(N, E); tau = vc(N, E)
            # leading term: number of strata of top dimension times p^(n - psi) up to (1 - 1/p)^..; check exponent
            okdim = p ** (n - ps) * (1 - 1 / p) ** N <= cnt <= (2 ** N) * p ** (n - ps)
            cases += 1
            stats[(tau, ps)] = stats.get((tau, ps), 0) + 1
            if cnt != formula or not okdim or not (tau <= ps <= 2 * tau):
                bad += 1; print("VIOLATION", N, E, p, cnt, formula, ps, tau)
            # upper bound identity f = sum_{v in C} x_v * g_v for a minimum cover C
            C = min(covers(N, E), key=lambda m: bin(m).count("1"))
            tot = {}
            assigned = {}
            for j, e in enumerate(E):
                v = next(v for v in e if C >> v & 1); assigned.setdefault(v, []).append(j)
            for v, js in assigned.items():
                xv = {tuple(1 if i == v else 0 for i in range(n)): 1}
                g = {}
                for j in js:
                    m = [0] * n
                    for u in E[j]: m[u] += 1
                    m[v] -= 1; m[N + j] += 1
                    g[tuple(m)] = 1
                assert all(sum(m) == k for m in g)          # positive degree k
                tot = padd(tot, pmul(xv, g, p), p)
            if tot != f or len(assigned) > tau:
                bad += 1; print("IDENTITY VIOLATION", N, E)
    print("psi: %d (hypergraph, p) cases with p in {2,3,5}; brute count of V(grad f_H) != stratum formula, "
          "wrong exponent, psi outside [VC, 2 VC] or decomposition identity failing: %d" % (cases, bad))
    print("psi: (VC, psi) histogram:", sorted(stats.items()))

def test_f042():
    for n in range(2, 8):
        E = list(itertools.combinations(range(n), 2))
        print("K_%d: VC = %d, psi = %d" % (n, vc(n, E), psi(n, E)))
    for n in range(1, 5):
        E = [(i, n + j) for i in range(n) for j in range(n)]
        print("K_{%d,%d}: VC = %d, psi = %d" % (n, n, vc(2 * n, E), psi(2 * n, E)))
    rng = random.Random(5); bad = 0; tot = 0
    for trial in range(200):
        n = rng.randint(2, 6)
        E0 = [e for e in itertools.combinations(range(n), 2) if rng.random() < 0.5]
        E = E0 + [(v, n + v) for v in range(n)]
        tot += 1
        if vc(2 * n, E) != n or psi(2 * n, E) != 2 * n: bad += 1; print("pendant: ", n, E0, vc(2*n, E), psi(2*n, E))
    print("pendant edge at every vertex (graphs, n <= 6): %d instances, VC != n or psi != 2n: %d" % (tot, bad))
    # 3-uniform pendant version: edge {v, a_v, b_v}
    bad = tot = 0
    for trial in range(60):
        sizes = [2, 2, 2]
        N, E0 = rand_hyper(3, sizes, rng.randint(1, 5), rng)
        E = list(E0) + [(v, N + 2 * v, N + 2 * v + 1) for v in range(N)]
        tot += 1
        t, ps = vc(3 * N, E), psi(3 * N, E)
        if t != N or ps != 2 * N: bad += 1
    print("pendant hyperedge at every vertex (k = 3): %d instances, VC != N or psi != 2N: %d" % (tot, bad))

if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "ar": test_ar(1)
    elif mode == "psi": test_psi(2)
    elif mode == "f042": test_f042()
    elif mode == "nu": test_nu(3)
