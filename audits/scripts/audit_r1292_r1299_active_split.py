#!/usr/bin/env python3
"""Second AI audit, run 86: MILESTONE_B_FILTERS_CLAUDE.md Sections 152 to 159 (R347 to R352).
Independent of experiments/s41/r1292..r1299. Standard library only.
Modes: act, actc, one, diff, split, rem   (no argument: all)
Reuses the helpers of audit_r1285_r1291_signed_tail.py (same directory).
"""
import sys, os, itertools, random
from fractions import Fraction as Fr
from math import comb
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from audit_r1285_r1291_signed_tail import A, subsets, tail, padd, pmul, ppow, val, rand_phi, phi_val, tail_poly

def cdiv(a, b): return -(-a // b)

def mode_act():
    """R347 (a), (b): active thresholds r_i in [1, Phi_i(K)] exactly (the event {A(W,K) = A}), inactive gates frozen at
    arbitrary constants; valuation of the weighted tail >= ceil(v0/t) - |A|."""
    rng = random.Random(1292); n = bad = att = 0
    K = list(range(6)); subs = subsets(K); full = frozenset(K)
    for trial in range(40):
        k = rng.choice([2, 3, 4]); t = rng.choice([1, 2])
        Ps = [rand_phi(rng, K, rng.randint(2, 3), t, cmax=1) for _ in range(k)]
        act = [i for i in range(k) if rng.random() < 0.6][:2] or [0]
        const = {i: rng.randint(0, 1) for i in range(k) if i not in act}
        table = {y: rng.randint(0, 1) for y in itertools.product([0, 1], repeat=k)}
        lams = {i: {0: Fr(1), 1: Fr(rng.choice([1, 2, -1, 3]))} for i in act}
        R = {i: phi_val(Ps[i], full) for i in act}
        F = {U: {} for U in subs}
        for rv in itertools.product(*[range(1, R[i] + 1) for i in act]):
            w = {0: Fr(1)}
            for i, r in zip(act, rv): w = pmul(w, ppow(lams[i], r - 1))
            for U in subs:
                y = [0] * k
                for i in const: y[i] = const[i]
                for i, r in zip(act, rv): y[i] = int(phi_val(Ps[i], U) >= r)
                if table[tuple(y)]: F[U] = padd(F[U], w)
        for v0 in range(1, 7):
            T = tail_poly(F, subs, v0); pred = max(0, cdiv(v0, t) - len(act))
            n += 1; bad += val(T) < pred; att += (val(T) == pred)
    print(f"act: R347 (b) valuation >= ceil(v_0/t) - |A| with inactive gates frozen: {n} cases, violations {bad}, attained {att}")

def binpmf(n, p):
    return [comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(n + 1)]

def act_probs(n, a, d, p=0.5):
    """Exact Pr[gate deg(0) >= d active], Pr[gates at 0 and 1 both active]; W ~ G(n,p), K ~ vertices indep. with prob a."""
    def q(c, rest, e):   # Pr[pk + out + e < d, c + out + [x has the other marked vertex] ... >= d]
        pk = binpmf(c, p); out = binpmf(rest, p); s = 0.0
        for o in range(rest + 1):
            if c + o + (1 if e is not None else 0) < d: continue
            lim = d - o - (e or 0)     # need pk < lim
            s += out[o] * sum(pk[:max(0, min(lim, c + 1))])
        return s
    pc1 = binpmf(n - 1, a); P1 = a * sum(pc1[c] * q(c, n - 1 - c, None) for c in range(n))
    pc2 = binpmf(n - 2, a)
    P2 = a * a * sum(pc2[c] * (p * q(c, n - 2 - c, 1) ** 2 + (1 - p) * q(c, n - 2 - c, 0) ** 2) for c in range(n - 1))
    return P1, P2

def act_same(n, a, d, p=0.5):
    """Exact Pr[gates deg(0) >= d and deg(0) >= d + 1 both active]."""
    pc = binpmf(n - 1, a); s = 0.0
    for c in range(n):
        pk = binpmf(c, p); out = binpmf(n - 1 - c, p)
        for o in range(n - c):
            if c + o >= d + 1: s += pc[c] * out[o] * sum(pk[:max(0, min(d - o, c + 1))])
    return a * s

def brute_act(n, a, d):
    """Brute force over all graphs and all K (p = 1/2)."""
    pairs = list(itertools.combinations(range(n), 2)); P1 = P2 = P2same = 0.0
    for g in range(1 << len(pairs)):
        adj = [[0] * n for _ in range(n)]
        for b, (x, y) in enumerate(pairs):
            if g >> b & 1: adj[x][y] = adj[y][x] = 1
        deg = [sum(r) for r in adj]
        for km in range(1 << n):
            K = [v for v in range(n) if km >> v & 1]; pr = a ** len(K) * (1 - a) ** (n - len(K)) / (1 << len(pairs))
            def active(x, dd): return x in K and deg[x] < dd and deg[x] + sum(1 for y in K if y != x and not adj[x][y]) >= dd
            a0 = active(0, d); a1 = active(1, d)
            P1 += pr * a0; P2 += pr * (a0 and a1); P2same += pr * (a0 and active(0, d + 1))
    return P1, P2, P2same

def mode_actc():
    """R347 (c): Pr[|A| >= j] <= C(k, j) (rho kappa / n)^j is not an inequality."""
    P1, P2, P2s = brute_act(5, 0.4, 3); f1, f2 = act_probs(5, 0.4, 3)
    print(f"actc: n=5 a=0.4 d=3 brute force: P[one active]={P1:.6f} P[two vertices active]={P2:.6f} (formula {f1:.6f}, {f2:.6f}); "
          f"ratio P2/P1^2 = {P2 / P1 ** 2:.3f}; same vertex, levels d and d+1: P[both active]={P2s:.6f}, ratio to P1^2 = {P2s / P1 ** 2:.2f}")
    for n, kappa in [(100, 6.0), (1000, 6.0), (1000, 2.0), (1000, 20.0)]:
        d = (n - 1) // 2 + 1; P1, P2 = act_probs(n, kappa / n, d)
        line = f"actc: n={n} kappa={kappa} d={d}: P[one active]={P1:.5g} P[two active]={P2:.5g} ratio P2/P1^2={P2 / P1 ** 2:.3f}"
        if n == 100:
            Ps = act_same(n, kappa / n, d); line += f" | same vertex, levels d and d+1: P[both active]={Ps:.5g} = {Ps / P1 ** 2:.0f} P1^2"
            for k in (5, 10, 20, 40):
                line += f" | k={k}: k P1={k * P1:.4f}, C(k,2) P1^2={comb(k, 2) * P1 ** 2:.5f}, C(k,2) P2={comb(k, 2) * P2:.5f}"
        print(line)
        # auditor Lemma ACT': Pr[j given distinct-vertex degree gates all active] <= (kappa/n)^j mstar^j E[(|K|-1)^j | J in K]
        #                     <= (2 kappa (kappa + j) mstar / n)^j,  mstar = max_k Pr[Bin(n - j, 1/2) = k]
        a = kappa / n
        for j, P in ((1, P1), (2, P2)):
            ms = max(binpmf(n - j, 0.5)); pm = binpmf(n - j, a)
            mid = a ** j * ms ** j * sum(pm[x] * (j - 1 + x) ** j for x in range(n - j + 1))
            print(f"actc:    ACT' j={j}: exact {P:.5g} <= {mid:.5g} <= {(2 * kappa * (kappa + j) * ms / n) ** j:.5g}: {P <= mid <= (2 * kappa * (kappa + j) * ms / n) ** j}")

def mode_one():
    """R348: window sum formula and valuation >= ceil(v0/t) - 1 for every k."""
    lam = Fr(7, 5); bad = 0
    for Phi in range(0, 5):
        for c in range(5, 9):
            M = 12; direct = sum(lam ** psi for psi in range(0, M + 1) if Phi + psi >= c)
            true = (lam ** (M + 1) - lam ** (c - Phi)) / (lam - 1)
            text = lam ** c * (lam ** (-Phi) - lam ** (-M)) / (1 - 1 / lam)
            bad += (direct != true)
            if Phi == 1 and c == 6: ex = (direct, text)
    print(f"one: window sum = (lam^(M+1) - lam^(c-Phi))/(lam-1): mismatches {bad}; text formula at Phi=1,c=6,M=12,lam=7/5: {float(ex[1]):.4f} vs direct {float(ex[0]):.4f}")
    rng = random.Random(1293); n = badv = att = 0
    K = list(range(6)); subs = subsets(K); full = frozenset(K)
    for trial in range(30):
        t = rng.choice([1, 2, 3]); P = rand_phi(rng, K, rng.randint(3, 6), t, cmax=2); mx = phi_val(P, full)
        k = rng.choice([1, 2, 4, 6]); M = mx + 8
        th = [rng.randint(mx, M) for _ in range(k)]
        table = {y: rng.randint(0, 1) for y in itertools.product([0, 1], repeat=k)}
        l = {0: Fr(1), 1: Fr(rng.choice([1, 2, -1]))}
        F = {U: {} for U in subs}
        for psi in range(0, M + 1):
            w = ppow(l, psi)
            for U in subs:
                x = phi_val(P, U) + psi
                if table[tuple(int(x >= c) for c in th)]: F[U] = padd(F[U], w)
        for v0 in range(1, 7):
            T = tail_poly(F, subs, v0); pred = max(0, cdiv(v0, t) - 1)
            n += 1; badv += val(T) < pred; att += (val(T) == pred)
    print(f"one: R348 valuation >= ceil(v_0/t) - 1 for k in {{1,2,4,6}} gates of one statistic: {n} cases, violations {badv}, attained {att}")

def mode_diff():
    rng = random.Random(1294); bad = n = 0
    for trial in range(300):
        m = rng.randint(1, 12); s = rng.randint(2, 8); w = [rng.randint(-9, 9) for _ in range(m)]
        lhs = sum(w[r - 1] * A(m, r, s) for r in range(1, m + 1))
        D = [w[:]]
        while len(D[-1]) > 1: D.append([D[-1][i + 1] - D[-1][i] for i in range(len(D[-1]) - 1)])
        rhs = sum(D[j][0] * comb(m, j + 1) for j in range(s - 1, m))
        n += 1; bad += lhs != rhs
    # consequence (b): w_r = r^D lam^(r-1), lam = 1 + eps: valuation s - 1 - D
    out = []
    for m, s in [(10, 4), (12, 6)]:
        for Dg in range(0, 3):
            T = {}
            for r in range(1, m + 1):
                T = padd(T, ppow({0: Fr(1), 1: Fr(1)}, r - 1), Fr(r ** Dg * A(m, r, s)))
            out.append(val(T))
    print(f"diff: R349 identity on {n} random integer instances: mismatches {bad}; valuations for r^D lam^(r-1), (m,s)=(10,4),(12,6), D=0,1,2: {out}")

def rand_monotone(rng, subs, K, dens):
    mins = [frozenset(rng.sample(K, rng.randint(1, 3))) for _ in range(rng.randint(0, dens))]
    if rng.random() < 0.1: mins = [frozenset()]
    return {U: int(any(mn <= U for mn in mins)) for U in subs}

def mode_split():
    """R350, R351: identities and bounds on random instances; ULR' bound for arbitrary Boolean functions."""
    rng = random.Random(1296); K = list(range(6)); subs = subsets(K); E = frozenset(); full = frozenset(K)
    n1 = b1 = n2 = b2 = nb = bb = nonc = 0; maxR = 0
    for trial in range(400):
        v0 = rng.randint(1, 6); bound = 2 ** v0 * comb(len(K), v0)
        Fl = rand_monotone(rng, subs, K, 2); Fg = rand_monotone(rng, subs, K, 4)
        F = {U: Fl[U] | Fg[U] for U in subs}
        R = tail(F, subs, v0) - (1 - Fl[E]) * tail(Fg, subs, v0)
        const = Fl[E] == Fl[full]
        n1 += 1; b1 += (const and R != 0) or abs(R) > 2 * bound
        a = rng.randint(1, 3); b = rng.randint(1, 2)
        Ls = [rand_monotone(rng, subs, K, 1) for _ in range(a)]; Gs = [rand_monotone(rng, subs, K, 4) for _ in range(b)]
        H = {y: rng.randint(0, 1) for y in itertools.product([0, 1], repeat=a + b)}
        FF = {U: H[tuple([L[U] for L in Ls] + [G[U] for G in Gs])] for U in subs}
        Const = all(L[E] == L[full] for L in Ls)
        main = 0
        if Const:
            l = tuple(L[E] for L in Ls)
            main = tail({U: H[l + tuple(G[U] for G in Gs)] for U in subs}, subs, v0)
        R2 = tail(FF, subs, v0) - main
        n2 += 1; b2 += (Const and R2 != 0) or abs(R2) > bound; nonc += (not Const); maxR = max(maxR, abs(R2) / bound)
        h = {U: rng.randint(0, 1) for U in subs}
        nb += 1; bb += abs(tail(h, subs, v0)) > bound
    print(f"split: R350 on {n1} random (F_loc, F_glob, v_0): violations {b1}; R351 on {n2} random (H, L, G): violations {b2} "
          f"(Const failed in {nonc}; max |R| / (2^v0 C(|K|,v0)) = {maxR:.3f}); ULR' bound for {nb} arbitrary Boolean h: violations {bb}")

def mode_rem():
    """R352: Pr[NC] against the RMI sum, exact enumeration, n = 5, p' = 1/2."""
    n = 5; pairs = list(itertools.combinations(range(n), 2)); idx = {e: i for i, e in enumerate(pairs)}; NP = len(pairs)
    def mask(es): return sum(1 << idx[tuple(sorted(e))] for e in es)
    tri = lambda x, y, z: mask([(x, y), (y, z), (x, z)])
    locs = {"triangle 012": [tri(0, 1, 2)], "edge 01": [mask([(0, 1)])], "01 and 23": [mask([(0, 1), (2, 3)])],
            "triangle 012 or 234": [tri(0, 1, 2), tri(2, 3, 4)], "path 0-1-2-3": [mask([(0, 1), (1, 2), (2, 3)])]}
    vsets = [frozenset(c) for u in range(2, n + 1) for c in itertools.combinations(range(n), u)]
    emask = {U: mask(itertools.combinations(sorted(U), 2)) for U in vsets}
    for kappa in (1.0, 2.5):
        a = kappa / n; Ksets = [frozenset(v for v in range(n) if km >> v & 1) for km in range(1 << n)]
        prK = {K: a ** len(K) * (1 - a) ** (n - len(K)) for K in Ksets}
        for sel in (["triangle 012"], ["edge 01", "01 and 23"], list(locs)):
            fs = [locs[s] for s in sel]
            ev = lambda terms, W: any(W & t == t for t in terms)
            infl = [0.0] * len(fs); pnc = 0.0; j0 = 0
            # influence (pivotal probability) and maximal size of a minimal repair
            for W in range(1 << NP):
                for i, terms in enumerate(fs):
                    for b in range(NP):
                        if not (W >> b & 1) and (not ev(terms, W)) and ev(terms, W | 1 << b): infl[i] += 2 / (1 << NP)  # Pr[e pivotal] = 2 Pr[e absent and pivotal]
                # non-constant on subsets of K  <=>  L(W) = 0 and L(W + E(K)) = 1
                bad = [K for K in Ksets if len(K) >= 2 and any((not ev(t, W)) and ev(t, W | emask[K]) for t in fs)]
                pnc += sum(prK[K] for K in bad) / (1 << NP)
            for terms in fs:
                for W in range(0, 1 << NP, 7):
                    if ev(terms, W): continue
                    reps = [U for U in vsets if ev(terms, W | emask[U])]
                    for U in reps:
                        if not any(V < U for V in reps): j0 = max(j0, len(U) + 1)
            from math import factorial
            bound = sum(0.5 * 3 ** (comb(u, 2) - 1) * kappa ** u * I / (n * n * factorial(u - 2)) for I in infl for u in range(2, j0))
            print(f"rem: n=5 kappa={kappa} parts={sel if len(sel) < 3 else 'all five'}: sum I = {sum(infl):.4f}, j_0 = {j0}, Pr[NC] = {pnc:.5f}, R352 bound = {bound:.5f}, ok = {pnc <= bound + 1e-12}")

if __name__ == "__main__":
    modes = sys.argv[1:] or ["act", "actc", "one", "diff", "split", "rem"]
    for md in modes: globals()["mode_" + md]()
