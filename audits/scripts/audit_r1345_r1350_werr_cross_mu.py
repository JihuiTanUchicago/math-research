#!/usr/bin/env python3
"""Audit run 94: MILESTONE_B_FILTERS_CLAUDE.md Sections 206 to 211 (rounds 1345 to 1350; R387 to R393).
Standard library only.  Run:  python3 audits/scripts/audit_r1345_r1350_werr_cross_mu.py   (about 20 s)

T1  table of Section 206 (k = t(n, p), v_c, B(k, v_c + 1), B(k, 5)).
T2  Lemma WERR, exact, 6 vertices, K = all vertices: the TAILF step and the final inequality.
T3  Lemma MU: Moebius formula, c_v = sum_(|U| = v) E mu_W(U), the triangle inequality
    |window| <= E #{families of distinct minimal missing sets with union of size > v_c}  (always true),
    and the two-set truncation |window| <= H1 + U2  (false: three disjoint edges; three triangles).
T4  Lemma CIDW literally: D = OR of all pairs inside Y.  c_v(D) = (1-p)^C(y,2) (-1)^v (v-1) C(y,v) (checked by brute
    force), and the stated bound L sum_(v > v_c) B_v [k]_v/[n]_v is violated at p = 0.02, n = 1e10, y = 30.
    The n = 7 table of Section 211 does not violate the stated bound (B_v >= 1).
T5  Lemma CROSS step 3 (link identity for Moebius coefficients) and the form of dG.
T6  Lemma SMD, model values at n = 1e3 (first two relative differences), with Decimal.
"""
import itertools, math, random
from fractions import Fraction as Fr
from decimal import Decimal as Dc, getcontext

def B(k, v0): return 1 + sum(math.comb(k, i) * math.comb(k - i - 1, v0 - i - 1) for i in range(v0))
def logE(v, n, p): return sum(math.log(n - j) for j in range(v)) - math.lgamma(v + 1) + math.comb(v, 2) * math.log(p)
def logT(v, k, n, p): return math.log(math.comb(k, v)) - 0.5 * logE(v, n, p)       # T_v = C(k, v)/sqrt(E #K_v)  (LAYERS' (a))
def tclique(n, p):
    t = 3
    while logE(t, n, p) > -math.log(n): t += 1
    return t
def vc_of(k, n, p):
    thr = math.log(math.log(n) ** 8 / (n * (n - 1) / 2))
    v = 5
    while v <= k and logT(v, k, n, p) <= thr: v += 1
    return v - 1
def falling(x, v):
    r = 1
    for j in range(v): r *= (x - j)
    return r

def t1():
    print("T1  Section 206 table")
    for n, kk, vv in [(10**4, 23, 18), (10**6, 35, 30), (10**9, 54, 48), (10**12, 73, 67)]:
        k = tclique(n, 0.5); vc = vc_of(k, n, 0.5)
        print(f"   n={n:.0e} k={k} (file {kk}) v_c={vc} (file {vv}) B(k,v_c+1)={B(k, vc + 1):.2e} N={n*(n-1)/2:.2e} B(k,5)={B(k, 5):.2e}"
              f"  sum_(5..v_c) T_v * N/(ln n)^8 = {sum(math.exp(logT(v, k, n, 0.5)) for v in range(5, vc + 1)) * (n*(n-1)/2) / math.log(n)**8:.3g}")

# ---------- small exact machinery: graphs on nv vertices as bitmasks over pairs
def setup(nv):
    E = list(itertools.combinations(range(nv), 2)); idx = {e: i for i, e in enumerate(E)}
    def emask(U): return sum(1 << idx[e] for e in itertools.combinations(sorted(U), 2))
    return E, idx, emask
def subsets(nv): return [tuple(j for j in range(nv) if u >> j & 1) for u in range(1 << nv)]

def profile_cv(nv, k, abar):
    """c_v from abar(i) = sum_v c_v [i]_v/[nv]_v, i = 0..k (triangular)."""
    c = []
    for i in range(k + 1):
        c.append((abar[i] - sum(c[v] * Fr(falling(i, v), falling(nv, v)) for v in range(i))) / Fr(falling(i, i), falling(nv, i)))
    return c

def t2():
    print("T2  Lemma WERR, 6 vertices, k = 6, p = 1/2, v_c = 5 (window = layer 6, middle = layer 5)")
    nv = 6; E, idx, emask = setup(nv); ne = len(E); rng = random.Random(94); bad = 0
    subs = subsets(nv); em = [emask(U) for U in subs]; size = [len(U) for U in subs]
    for trial in range(6):
        q = rng.choice([0.002, 0.02, 0.2])
        A = [rng.random() < 0.5 for _ in range(1 << ne)]
        m = [a ^ (rng.random() < q) for a in A]
        g = [int(x) - int(y) for x, y in zip(m, A)]
        eps0 = Fr(sum(abs(x) for x in g), 1 << ne)
        # abar(i), E|g| under X_i
        ab = [Fr(0)] * (nv + 1); ea = [Fr(0)] * (nv + 1)
        for u, U in enumerate(subs):
            s = sum(g[w | em[u]] for w in range(1 << ne)); sa = sum(abs(g[w | em[u]]) for w in range(1 << ne))
            ab[size[u]] += Fr(s, (1 << ne) * math.comb(nv, size[u])); ea[size[u]] += Fr(sa, (1 << ne) * math.comb(nv, size[u]))
        c = profile_cv(nv, nv, ab)
        tail5 = c[5] + c[6]
        tailf = ab[6] + sum((-1) ** (5 - i) * math.comb(6, i) * math.comb(6 - i - 1, 4 - i) * ab[i] for i in range(5))
        dens = all(abs(ab[i]) <= 2 ** 6 * eps0 for i in range(5)) and all(ea[i] <= 2 ** math.comb(i, 2) * eps0 for i in range(5))
        T5 = 2 ** 5 * falling(6, 5) / math.sqrt(120 * falling(6, 5))
        rhs = float(ea[6]) + 2 ** 6 * (B(6, 5) - 1) * float(eps0) + math.sqrt(float(eps0)) * T5
        ok = tail5 == tailf and dens and abs(float(c[6])) <= rhs
        bad += not ok
        print(f"   q={q}: eps_0={float(eps0):.4f} eps_k={float(ea[6]):.4f} window={float(c[6]):+.4f} layer5={float(c[5]):+.4f} bound={rhs:.3f}  TAILF step exact: {tail5 == tailf}  density step: {dens}")
    print("   failures:", bad)

def mu_of(fv, nv):
    mu = list(fv)
    for i in range(nv):
        for u in range(1 << nv):
            if u >> i & 1: mu[u] -= mu[u ^ (1 << i)]
    return mu

def dnf_stats(nv, terms, vc, p=Fr(1, 2)):
    """terms: list of vertex tuples. Returns window (via MU), window (via profile), A, H1, U2, FAM (all families)."""
    E, idx, emask = setup(nv); ne = len(E); tm = [emask(t) for t in terms]
    pc = [bin(u).count('1') for u in range(1 << nv)]
    subs = subsets(nv); em = [emask(U) for U in subs]
    win = A = H1 = U2 = FAM = Fr(0); ab = [Fr(0)] * (nv + 1); cache = {}
    for w in range(1 << ne):
        wt = p ** bin(w).count('1') * (1 - p) ** (ne - bin(w).count('1'))
        for u in range(1 << nv):
            if any((w | em[u]) & t == t for t in tm): ab[pc[u]] += wt / math.comb(nv, pc[u])
        if any(w & t == t for t in tm): continue
        key = []
        for t in tm:
            miss = t & ~w; s = 0
            for b in range(ne):
                if miss >> b & 1: s |= (1 << E[b][0]) | (1 << E[b][1])
            key.append(s)
        key = tuple(key)
        if key not in cache:
            V = sorted(set(key)); mins = [a for a in V if not any(b != a and (b & a) == b for b in V)]
            fv = [1 if any((u & a) == a for a in mins) else 0 for u in range(1 << nv)]
            direct = [1 if any((w | em[u]) & t == t for t in tm) else 0 for u in range(1 << nv)]
            assert fv == direct                                           # f_W(U) = OR_t [V_t subset U]
            mu = mu_of(fv, nv)
            fam = [0] * (1 << nv); sgn = [0] * (1 << nv)
            for r in range(1, len(mins) + 1):
                for J in itertools.combinations(mins, r):
                    un = 0
                    for a in J: un |= a
                    fam[un] += 1; sgn[un] += (-1) ** (r + 1)
            assert all(mu[u] == sgn[u] for u in range(1, 1 << nv))           # Lemma MU
            cache[key] = (sum(mu[u] for u in range(1 << nv) if pc[u] > vc), sum(abs(mu[u]) for u in range(1 << nv) if pc[u] > vc),
                          sum(1 for x in key if pc[x] > vc),
                          sum(1 for a, b in itertools.combinations(mins, 2) if pc[a | b] > vc and pc[a] <= vc and pc[b] <= vc),
                          sum(fam[u] for u in range(1 << nv) if pc[u] > vc))
        a, b, c, d, e = cache[key]
        win += wt * a; A += wt * b; H1 += wt * c; U2 += wt * d; FAM += wt * e
    cv = profile_cv(nv, nv, ab)
    return win, sum(cv[vc + 1:]), A, H1, U2, FAM, cv

def t3():
    print("T3  Lemma MU (asserted inside), window via MU = window via profile, |window| <= FAM, and |window| <= H1 + U2 ?")
    rng = random.Random(1394)
    cases = [("3 disjoint edges", 6, [(0, 1), (2, 3), (4, 5)], 5), ("3 triangles in a ring", 6, [(0, 1, 2), (2, 3, 4), (4, 5, 0)], 5),
             ("3 disjoint edges", 6, [(0, 1), (2, 3), (4, 5)], 4)]
    for _ in range(5):
        x = rng.choice([2, 3, 4]); cases.append((f"random {x}-cliques", 6, [tuple(sorted(rng.sample(range(6), x))) for _ in range(rng.choice([3, 5, 8]))], rng.choice([3, 4, 5])))
    for name, nv, terms, vc in cases:
        win, winp, A, H1, U2, FAM, cv = dnf_stats(nv, terms, vc)
        print(f"   {name:22s} L={len(terms)} v_c={vc}: window={float(win):+.5f} (profile {float(winp):+.5f}, equal: {win == winp}) A={float(A):.4f} "
              f"H1={float(H1):.4f} U2={float(U2):.4f} FAM={float(FAM):.4f}  |win|<=FAM: {abs(win) <= FAM}  |win|<=H1+U2: {abs(win) <= H1 + U2}")

def t4():
    print("T4  Lemma CIDW (stated inequality) for D = OR of all pairs inside Y")
    # brute force check of c_v on 5 vertices, y = 4, p = 3/10
    nv = 5; y = 4; p = Fr(3, 10)
    terms = list(itertools.combinations(range(y), 2))
    cv = dnf_stats(nv, terms, 3, p)[6]
    pred = [None, None] + [(1 - p) ** math.comb(y, 2) * (-1) ** v * (v - 1) * math.comb(y, v) for v in range(2, nv + 1)]
    print("   c_v brute force = closed form (v = 2..5):", all(cv[v] == pred[v] for v in range(2, nv + 1)), [str(cv[v]) for v in range(2, nv + 1)])
    for p, n, y in [(0.02, 10**10, 30), (0.02, 10**8, 30), (0.05, 10**10, 22), (0.5, 10**6, 40)]:
        k = tclique(n, p); vc = vc_of(k, n, p); L = math.comb(y, 2)
        def logB(v): return max(math.log(math.comb(x, v)) + (math.comb(x, 2) - math.comb(v, 2)) * math.log(p) for x in range(v, 6 * k + 1))
        w = lambda v: math.exp(sum(math.log(k - j) - math.log(n - j) for j in range(v)) - sum(math.log(k - j) - math.log(n - j) for j in range(vc + 1)))
        top = min(k, y)
        window = sum((1 - p) ** math.comb(y, 2) * (-1) ** v * (v - 1) * math.comb(y, v) * w(v) for v in range(vc + 1, top + 1))
        bound = L * sum(math.exp(logB(v)) * w(v) for v in range(vc + 1, k + 1))
        print(f"   p={p} n={n:.0e} k=t={k} v_c={vc} y={y} L={L}: |window| / ([k]_(v_c+1)/[n]_(v_c+1)) = {abs(window):.4g}; CIDW bound / (same) = {bound:.4g}; violated: {abs(window) > bound}")
    print("   Section 211 table, row 12 x K_4, v_c = 4, k = n = 7: stated bound >= L (k - v_c) = 36 > 4.408 (B_v >= 1): not violated")

def t5():
    print("T5  Lemma CROSS: link identity and dG")
    rng = random.Random(5); k = 6; bad = 0
    for _ in range(50):
        h = [rng.randint(-3, 3) for _ in range(1 << k)]
        a = rng.sample(range(k), rng.choice([1, 2, 3])); am = sum(1 << j for j in a)
        g = [h[u] if u & am == am else 0 for u in range(1 << k)]
        mg = mu_of(g, k)
        rest = [j for j in range(k) if not am >> j & 1]
        link = []
        for s in range(1 << len(rest)):
            u = am | sum(1 << rest[j] for j in range(len(rest)) if s >> j & 1); link.append(h[u])
        ml = mu_of(link, len(rest))
        for s in range(1 << len(rest)):
            u = am | sum(1 << rest[j] for j in range(len(rest)) if s >> j & 1)
            bad += mg[u] != ml[s]
        bad += any(mg[u] != 0 for u in range(1 << k) if u & am != am)
    # dG = 1{theta' - Delta_L(U) <= j' < theta'} on 5 vertices, K = {0,1,2,3}
    nv = 5; E, idx, emask = setup(nv); ne = len(E); EK = emask(range(4))
    for theta in [3, 5, 6]:
        for w in range(1 << ne):
            for U in [(0, 1), (0, 1, 2), (0, 1, 2, 3), (1, 3)]:
                eu = emask(U); Lp = w & EK; jo = bin(w & ~EK).count('1'); th = theta - bin(Lp).count('1'); dl = bin(eu & ~Lp).count('1')
                dG = int(bin(w | eu).count('1') >= theta) - int(bin(w).count('1') >= theta)
                bad += dG != int(th - dl <= jo < th)
    print("   failures:", bad)

def t6():
    print("T6  Lemma SMD, model h = 1 - exp(-L [j]_e/[M]_e), n = 1e3, e = 28, j = M/2, h(j) = 1/2")
    getcontext().prec = 60
    n = 1000; M = n * (n - 1) // 2; e = 28; j = M // 2
    def ratio(jj):
        r = Dc(1)
        for i in range(e): r *= Dc(jj - i) / Dc(M - i)
        return r
    Lc = Dc(2).ln() / ratio(j)
    h = lambda jj: 1 - (-Lc * ratio(jj)).exp()
    d1 = h(j + 1) - h(j); d2 = h(j + 2) - 2 * h(j + 1) + h(j)
    print(f"   relative differences r = 1, 2: {float(abs(d1) / h(j)):.2e}, {float(abs(d2) / h(j)):.2e} (file: 7.8e-5, 2.4e-9); e/j = {e / j:.2e}")

if __name__ == "__main__":
    t1(); t2(); t3(); t4(); t5(); t6()
