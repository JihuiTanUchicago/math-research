"""Audit run 142: MILESTONE_B Sections 558 to 565 (R731 to R737) and FIXED_DEGREE_PLANTED_CLAUDE.md.
Python 3 standard library only.  Usage: python3 audit_r1691_r1697_single_step.py [A B C D E F]
A  R731: GF(2) degree and monomial count of 'a k-clique exists' (Moebius transform), n <= 6.
B  R732: exact Fourier identity and the bound, random 1-bounded F, n = 5 (k = 2, 3).
C  R734: all 2^21 quadratics without constant on 6 edges, n = 5, two edge sets, k = 2, 3;
         plus the auditor lemma: sum of level-1 Fourier coefficients of (-1)^q, q quadratic, is <= 3/2.
D  R736: degrees of thresholds (C(s-1,t-1) rule against the full ANF), the table of 564.2, cap m <= 64.
E  HOSTILE: non-threshold symmetric functions (square waves 1[(w + c) mod 2D >= D]) on a matching.
F  FIXED_DEGREE Step 0 / L4 / L3 on random non-classical polynomials (small N).
Reusable: anf(tt, m), sym_deg(f), law_match(n, k, m), adv_sym(n, k, m, f), level1(f)."""
import sys, math, random, itertools, cmath
from fractions import Fraction as Fr

def anf(tt, m):
    a = list(tt)
    for i in range(m):
        st = 1 << i
        for x in range(1 << m):
            if x & st: a[x] ^= a[x ^ st]
    return a

def pc(x): return bin(x).count('1')

def partA():
    for n, k in ((4, 3), (5, 3), (6, 3), (5, 4), (6, 4)):
        E = list(itertools.combinations(range(n), 2)); m = len(E); eid = {e: i for i, e in enumerate(E)}
        cl = [sum(1 << eid[e] for e in itertools.combinations(T, 2)) for T in itertools.combinations(range(n), k)]
        tt = [1 if any(g & c == c for c in cl) else 0 for g in range(1 << m)]
        a = anf(tt, m)
        print('A n=%d k=%d edges=%d degree=%d monomials=%d' % (n, k, m, max(pc(x) for x in range(1 << m) if a[x]), sum(a)))

def planted_weights(n, k, edges):
    """exact Pr_planted[pattern] and Pr_null[pattern] on the given edges, p = 1/2"""
    m = len(edges); Ks = list(itertools.combinations(range(n), k)); pl = [Fr(0)] * (1 << m)
    for K in Ks:
        forced = sum(1 << i for i, (a, b) in enumerate(edges) if a in K and b in K)
        w = Fr(1, len(Ks) * 2 ** (m - pc(forced)))
        for x in range(1 << m):
            if x & forced == forced: pl[x] += w
    return pl

def partB():
    rng = random.Random(1); n = 5
    E = list(itertools.combinations(range(n), 2)); m = len(E)
    for k in (2, 3):
        Ks = list(itertools.combinations(range(n), k))
        inK = [sum(1 << i for i, (a, b) in enumerate(E) if a in K and b in K) for K in Ks]
        pl = planted_weights(n, k, E); worst = Fr(0); maxratio = 0.0
        bound = 2 ** (math.comb(k, 2) / 2) * math.sqrt(math.comb(k, 2) / math.comb(n, 2))
        for trial in range(6):
            F = [Fr(rng.randint(-8, 8), 8) for _ in range(1 << m)] if trial % 2 else [Fr(rng.choice((-1, 1))) for _ in range(1 << m)]
            direct = sum(F[x] * pl[x] for x in range(1 << m)) - sum(F) / (1 << m)
            # hat F(S) only for S inside some E(K)
            need = set()
            for M in inK:
                s = M
                while s: need.add(s); s = (s - 1) & M
            hat = {S: sum(F[x] * (-1) ** pc(x & S) for x in range(1 << m)) / (1 << m) for S in need}
            ident = sum(hat[S] * (-1) ** pc(S) * Fr(sum(1 for M in inK if S & M == S), len(Ks)) for S in need)
            W = sum(sum(abs(hat[S]) for S in need if S & M == S) for M in inK) / len(Ks)
            worst = max(worst, abs(direct - ident)); assert abs(direct) <= W and float(W) <= bound + 1e-12
            maxratio = max(maxratio, float(abs(direct)) / bound)
        print('B n=5 k=%d: identity error (exact rationals) %s; Adv <= W <= bound %.4f holds; max Adv/bound %.3f' % (k, worst, bound, maxratio))

def partC():
    n = 5; sets = {'K4': list(itertools.combinations(range(4), 2)), 'tri+03,34,14': [(0, 1), (0, 2), (1, 2), (0, 3), (3, 4), (1, 4)]}
    m = 6; mons = [1 << i for i in range(m)] + [(1 << i) | (1 << j) for i in range(m) for j in range(i + 1, m)]
    montt = [sum(1 << x for x in range(64) if x & mm == mm) for mm in mons]      # truth tables as 64-bit masks
    W = []; names = []
    for nm, E in sets.items():
        for k in (2, 3):
            pl = planted_weights(n, k, E); den = math.comb(n, k) * 64
            W.append([int((pl[x] - Fr(1, 64)) * den) for x in range(64)]); names.append((nm, k, den))
    W.append([sum(1 if not (x >> i) & 1 else -1 for i in range(m)) for x in range(64)]); names.append(('level-1 sum', 0, 64))
    # chunk tables: weighted sum over set bits of a 16-bit chunk
    tabs = []
    for w in W:
        T = []
        for c in range(4):
            t = [0] * 65536
            for v in range(1, 65536):
                low = v & -v; t[v] = t[v ^ low] + w[16 * c + low.bit_length() - 1]
            T.append(t)
        tabs.append(T)
    tot = [sum(w) for w in W]; best = [0] * len(W); arg = [0] * len(W); tt = 0; code = 0
    for g in range(1, 1 << 21):
        b = (g & -g).bit_length() - 1; tt ^= montt[b]; code ^= 1 << b
        a0, a1, a2, a3 = tt & 65535, (tt >> 16) & 65535, (tt >> 32) & 65535, tt >> 48
        for i, T in enumerate(tabs):
            v = tot[i] - 2 * (T[0][a0] + T[1][a1] + T[2][a2] + T[3][a3])      # sum_x w(x) (-1)^f(x)
            if abs(v) > best[i]: best[i] = abs(v); arg[i] = code
    def show(c): return ' + '.join(''.join('x%d' % i for i in range(m) if mm >> i & 1) for j, mm in enumerate(mons) if c >> j & 1)
    for (nm, k, den), bv, c in zip(names, best, arg):
        if k: print('C %s k=%d: exact max Adv (plus-minus one units) = %s; single edge %s; one optimizer: %s' % (nm, k, Fr(bv, den), Fr(math.comb(k, 2), math.comb(n, 2)), show(c)))
        else: print('C auditor lemma: max over the 2^21 quadratics of |sum_i hat F(e_i)| = %s (claimed <= 3/2); one optimizer: %s' % (Fr(bv, den), show(c)))

def sym_deg(f):
    """GF(2) degree of the symmetric function w -> f[w] on m = len(f) - 1 variables"""
    m = len(f) - 1; d = 0
    for s in range(m + 1):
        if sum(f[w] for w in range(s + 1) if (s & w) == w) & 1: d = s          # C(s, w) odd iff w subset s
    return d

def th(m, t): return [1 if w >= t else 0 for w in range(m + 1)]

def law_match(n, k, m):
    """Pr[exactly j of m disjoint edges lie inside a uniform k-set], direct count"""
    tot = math.comb(n, k); out = []
    for j in range(m + 1):
        if 2 * j > k: out.append(Fr(0)); continue
        c = sum(math.comb(m - j, i) * 2 ** i * math.comb(n - 2 * m, k - 2 * j - i) for i in range(0, min(m - j, k - 2 * j) + 1))
        out.append(Fr(math.comb(m, j) * c, tot))
    return out

def adv_sym(n, k, m, f, law=None):
    """exact |E_planted f - E_null f| (0/1 outputs) for symmetric f of m matching edges, p = 1/2"""
    law = law or law_match(n, k, m); pm = 2 ** m
    null = Fr(sum(math.comb(m, c) * f[c] for c in range(m + 1)), pm); pl = Fr(0)
    for j, pj in enumerate(law):
        if pj: r = m - j; pl += pj * Fr(sum(math.comb(r, c) * f[c + j] for c in range(r + 1)), 2 ** r)
    return abs(pl - null)

def first_order(m, f):
    """(1/rho) d Adv: m/2 * E_{w ~ Bin(m-1,1/2)} (f(w+1) - f(w))"""
    return abs(Fr(m * sum(math.comb(m - 1, w) * (f[w + 1] - f[w]) for w in range(m)), 2 ** m))

def partD():
    bad = 0
    for m in range(1, 13):
        for t in range(1, m + 1):
            tt = [1 if pc(x) >= t else 0 for x in range(1 << m)]; a = anf(tt, m)
            d_full = max(pc(x) for x in range(1 << m) if a[x])
            d_rule = max(s for s in range(1, m + 1) if ((s - 1) & (t - 1)) == t - 1 and s >= t)
            bad += (d_full != d_rule) or (d_full != sym_deg(th(m, t)))
    print('D degree of TH_t on m <= 12 variables: full ANF versus the rule max{s <= m: C(s-1,t-1) odd}: mismatches', bad)
    print('D deg MAJ_m (t = ceil(m/2)), m = 1..16:', [sym_deg(th(m, (m + 1) // 2)) for m in range(1, 17)])
    for cap in (64, 200):
        degs = {(m, t): max(s for s in range(t, m + 1) if ((s - 1) & (t - 1)) == t - 1) for m in range(1, cap + 1) for t in range(1, m + 1)}
        row = []
        for D in (1, 2, 4, 8, 16, 32):
            v, m, t = max((float(first_order(m, th(m, t))), m, t) for (m, t), d in degs.items() if d <= D)
            row.append('D=%d: %.3f (m=%d,t=%d)' % (D, v, m, t))
        print('D thresholds, first order in rho, m <= %d:' % cap, '; '.join(row))
    for n, k in ((1000, 8), (10000, 16)):
        rho = Fr(math.comb(k, 2), math.comb(n, 2))
        print('D exact at n=%d k=%d (MAJ_(2D-1)):' % (n, k), ', '.join('D=%d: %.3f' % (D, float(adv_sym(n, k, 2 * D - 1, th(2 * D - 1, D)) / rho)) for D in (1, 2, 4, 8, 16, 32)))

def wave(m, D, c): return [1 if (w + c) % (2 * D) >= D else 0 for w in range(m + 1)]

def partE():
    # (1) formula against explicit enumeration of K, arbitrary symmetric f
    rng = random.Random(7); bad = 0
    for n, k, m in ((8, 4, 3), (8, 4, 4), (9, 5, 4), (7, 3, 3)):
        edges = [(2 * i, 2 * i + 1) for i in range(m)]; Ks = list(itertools.combinations(range(n), k))
        for _ in range(8):
            f = [rng.randint(0, 1) for _ in range(m + 1)]; pl = Fr(0)
            for K in Ks:
                forced = sum(1 << i for i, (a, b) in enumerate(edges) if a in K and b in K); free = [i for i in range(m) if not forced >> i & 1]
                pl += Fr(sum(f[pc(forced) + pc(y)] for y in range(1 << len(free))), 2 ** len(free) * len(Ks))
            bad += abs(pl - Fr(sum(math.comb(m, c) * f[c] for c in range(m + 1)), 2 ** m)) != adv_sym(n, k, m, f)
    print('E formula adv_sym against enumeration of K (32 random symmetric f): mismatches', bad)
    # (2) degree of the square wave: full ANF at m = 12, D = 4; symmetric rule for the others
    m, D = 12, 4
    for c in range(8):
        f = wave(m, D, c); a = anf([f[pc(x)] for x in range(1 << m)], m)
        assert max(pc(x) for x in range(1 << m) if a[x]) == sym_deg(f) <= D
    print('E square wave 1[(w+c) mod 8 >= 4] on 12 variables: GF(2) degree <= 4 for every shift c (full ANF, 4096 points)')
    # (3) all symmetric functions of degree <= D (D = 4, 8), first order, m <= cap
    for D, cap in ((2, 40), (4, 60), (8, 110)):
        best = (0, 0, 0)
        for m in range(1, cap + 1):
            basis = [[1 if (w & j) == j else 0 for w in range(m + 1)] for j in range(1, min(D, m) + 1)]   # C(w, j) mod 2
            wts = [math.comb(m - 1, w) for w in range(m)]
            f = [0] * (m + 1); prev = 0
            for g in range(1, 1 << len(basis)):
                b = (g & -g).bit_length() - 1; bb = basis[b]
                f = [x ^ y for x, y in zip(f, bb)]
                v = abs(sum(wts[w] * (f[w + 1] - f[w]) for w in range(m))) * m
                if v * 2 ** best[1] > best[0] * 2 ** m: best = (v, m, g ^ (g >> 1))
        v, m, code = best
        f = [sum(((w & j) == j) for j in range(1, D + 1) if code >> (j - 1) & 1) & 1 for w in range(m + 1)]
        print('E ALL symmetric functions of GF(2) degree <= %d on m <= %d matching edges, first order: best %.4f at m = %d, values f(0..m) = %s'
              % (D, cap, v / 2 ** m, m, ''.join(map(str, f))))
    # (4) square waves, exact advantage
    for n, k in ((1000, 8), (10000, 16)):
        rho = Fr(math.comb(k, 2), math.comb(n, 2)); row = []
        for D in (4, 8, 16, 32):
            cand = []
            for m in range(D, min(D * D + D, n // 2) + 1, max(1, D // 2)):
                c = (D - (m + 1) // 2) % (2 * D)                 # up-transition at w = ceil(m/2)
                cand.append((float(first_order(m, wave(m, D, c))), m, c))
            v1, m, c = max(cand); f = wave(m, D, c); assert m > 700 or sym_deg(f) <= D   # degree by the full rule when m <= 700
            ex = float(adv_sym(n, k, m, f) / rho); maj = float(adv_sym(n, k, 2 * D - 1, th(2 * D - 1, D)) / rho)
            row.append('D=%d: wave m=%d exact %.3f (first order %.3f) vs MAJ %.3f' % (D, m, ex, v1, maj))
        print('E n=%d k=%d, Adv/rho (0/1 units): ' % (n, k) + '; '.join(row))

def partF():
    rng = random.Random(3); worst0 = worst4 = worst3 = 0.0
    def e(t): return cmath.exp(2j * math.pi * t)
    def rand_nc(N, D):
        """table of 2^D P(x) mod 2^D: sum of c_A |x_A| 2^(D - j - 1), |A| + j <= D, plus alpha"""
        terms = []
        for r in range(1, D + 1):
            for A in itertools.combinations(range(N), r):
                for j in range(0, D - r + 1):
                    if rng.random() < 0.5: terms.append((sum(1 << i for i in A), 1 << (D - j - 1)))
        return [sum(c for A, c in terms if x & A == A) % (1 << D) for x in range(1 << N)]
    for N, D in ((4, 2), (4, 3), (5, 3), (5, 4)):
        for _ in range(4):
            P = rand_nc(N, D); M = 1 << D; X = 1 << N
            # degree check: all (D+1)-fold derivatives vanish (random directions)
            for _ in range(40):
                hs = [rng.randrange(1, X) for _ in range(D + 1)]; x = rng.randrange(X); tot = 0
                for sub in range(1 << (D + 1)):
                    y = x
                    for i in range(D + 1):
                        if sub >> i & 1: y ^= hs[i]
                    tot += (-1) ** (D + 1 - pc(sub)) * P[y]
                assert tot % M == 0
            # Step 0: Gamma o P = sum_c g(c) e(c P / M), |g(c)| <= 1
            Gam = [complex(rng.uniform(-1, 1) * 0.7, rng.uniform(-1, 1) * 0.7) for _ in range(M)]
            g = [sum(Gam[v] * e(-c * v / M) for v in range(M)) / M for c in range(M)]
            assert max(abs(z) for z in g) <= 1 + 1e-12
            worst0 = max(worst0, max(abs(Gam[P[x]] - sum(g[c] * e(c * P[x] / M) for c in range(M))) for x in range(X)))
            # L3: ||e(P)||_(U^D)^(2^D) = bias(T), T = top D-linear form
            def top(hs):
                tot = 0
                for sub in range(1 << D):
                    y = 0
                    for i in range(D):
                        if sub >> i & 1: y ^= hs[i]
                    tot += (-1) ** (D - pc(sub)) * P[y]
                tot %= M; assert tot in (0, M // 2); return 1 if tot else 0
            bias = 0; gow = 0.0
            for hs in itertools.product(range(X), repeat=D):
                bias += (-1) ** top(hs)
            bias /= X ** D
            f = [e(P[x] / M) for x in range(X)]
            def norm(fn, d):
                if d == 0: return sum(fn) / X
                return sum(norm([fn[x ^ h] * fn[x].conjugate() for x in range(X)], d - 1) for h in range(X)) / X
            gow = norm(f, D).real
            worst3 = max(worst3, abs(gow - bias)); assert bias >= -1e-12
    # L4: function of K polynomials of degree <= s = Fourier combination of <= 2^(sK) phases, |coeff| <= 1
    N, s, K = 5, 2, 2; M = 1 << s
    for _ in range(5):
        Rs = [rand_nc(N, s) for _ in range(K)]
        H = {v: complex(rng.uniform(-.7, .7), rng.uniform(-.7, .7)) for v in itertools.product(range(M), repeat=K)}
        co = {c: sum(H[v] * e(-sum(ci * vi for ci, vi in zip(c, v)) / M) for v in H) / M ** K for c in H}
        assert max(abs(z) for z in co.values()) <= 1 + 1e-12
        worst4 = max(worst4, max(abs(H[tuple(R[x] for R in Rs)] - sum(co[c] * e(sum(ci * R[x] for ci, R in zip(c, Rs)) / M) for c in co)) for x in range(1 << N)))
    print('F Step 0 max error %.1e; L3 (U^D norm^(2^D) = bias of the top form, non-classical P, D = 2, 3, 4) max error %.1e; L4 max error %.1e' % (worst0, worst3, worst4))

if __name__ == '__main__':
    parts = sys.argv[1:] or list('ABCDEF')
    for p in parts: globals()['part' + p]()
