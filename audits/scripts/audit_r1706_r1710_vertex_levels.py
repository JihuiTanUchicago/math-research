"""Audit run 144 (2026-12-11): independent checks for MILESTONE_B Sections 574 to 578 (R746 to R750).
Usage: python3 audits/scripts/audit_r1706_r1710_vertex_levels.py [A B C D E]   (all parts; about 1 minute)
 A  R746: read-once composition lemma at level 1 (five table rows and random unbalanced compositions, exact)
 B  R747: M_l by brute force (n = 7, k = 4) and the table of 575.2 (controlled range, maximal term)
 C  R748: vertex Moebius decomposition, n = 5 and 6, random F (exact rationals)
 D  R749: matching lemma (brute force n = 6) and the table of 577.2 by a direct count of full pairs in K
 E  R750: star / clique / K_(a,b) closed forms (brute force n = 6) and rows of 578.2
Plus-minus one units (F = (-1)^f); an edge present has character value -1."""
import sys, math, itertools, random
from fractions import Fraction as Fr
random.seed(144)

def level1(tt, n):
    """tt: list of +-1 values indexed by bitmask; returns list of hat(e_i) as Fractions"""
    return [Fr(sum(v * (1 - 2 * ((x >> i) & 1)) for x, v in enumerate(tt)), 1 << n) for i in range(n)]
def anf_deg(tt, n):
    a = [(1 - v) // 2 for v in tt]
    for i in range(n):
        for x in range(1 << n):
            if (x >> i) & 1: a[x] ^= a[x ^ (1 << i)]
    return max((bin(x).count('1') for x in range(1 << n) if a[x]), default=0)
def pm(b): return 1 - 2 * b
MAJ3 = lambda a, b, c: pm(int((a < 0) + (b < 0) + (c < 0) >= 2))
AND2 = lambda a, b: pm(int(a < 0 and b < 0))
def compose(G, inner, sizes):
    n = sum(sizes); tt = []
    for x in range(1 << n):
        bits = [pm((x >> i) & 1) for i in range(n)]; pos = 0; u = []
        for g, s in zip(inner, sizes):
            u.append(g(*bits[pos:pos + s])); pos += s
        tt.append(G(*u))
    return tt, n
def lemma_coeffs(G, inner, sizes):
    """right-hand side of R746 (i), computed exactly from the laws of the inner functions"""
    m = len(inner); mus = []; hats = []
    for g, s in zip(inner, sizes):
        t = [g(*[pm((x >> i) & 1) for i in range(s)]) for x in range(1 << s)]
        mus.append(Fr(sum(t), 1 << s)); hats.append(level1(t, s))
    out = []
    for j in range(m):
        if abs(mus[j]) == 1: out += [Fr(0)] * sizes[j]; continue
        e = Fr(0)
        for u in itertools.product((1, -1), repeat=m):
            pr = Fr(1)
            for l in range(m): pr *= (1 + u[l] * mus[l]) / 2
            e += pr * G(*u) * (u[j] - mus[j])
        out += [h * e / (1 - mus[j] ** 2) for h in hats[j]]
    return out
def partA():
    ident = lambda a: a
    def wave4(*u):
        w = sum(1 for a in u if a < 0); return pm(int((w + 2) % 8 >= 4))
    rows = [('MAJ3(x, x, MAJ3)', MAJ3, [ident, ident, MAJ3], [1, 1, 3], Fr(7, 4), 3),
            ('MAJ3 of MAJ3', MAJ3, [MAJ3] * 3, [3] * 3, Fr(9, 4), 4),
            ('MAJ3 of AND2', MAJ3, [AND2] * 3, [2] * 3, Fr(9, 8), 4),
            ('wave D=4 on 4 MAJ3', wave4, [MAJ3] * 4, [3] * 4, Fr(9, 4), 8),
            ('MAJ3 of (AND2, MAJ3, x)', MAJ3, [AND2, MAJ3, ident], [2, 3, 1], Fr(7, 4), 4)]
    ok = True
    for name, G, inner, sizes, want, wdeg in rows:
        tt, n = compose(G, inner, sizes); l1 = level1(tt, n); lem = lemma_coeffs(G, inner, sizes)
        s = sum(abs(c) for c in l1); d = anf_deg(tt, n)
        good = (l1 == lem and s == want and d == wdeg); ok &= good
        print('A %-26s n=%2d deg %d level-1 sum %s lemma exact %s  %s' % (name, n, d, s, l1 == lem, 'OK' if good else 'MISMATCH'))
    # random outer and inner tables, unbalanced
    bad = 0
    for trial in range(200):
        m = random.choice((2, 3)); sizes = [random.choice((1, 2, 3)) for _ in range(m)]
        tabs = [[random.choice((1, -1)) for _ in range(1 << s)] for s in sizes]
        Gt = [random.choice((1, -1)) for _ in range(1 << m)]
        inner = [(lambda *b, t=t: t[sum((1 << i) for i, v in enumerate(b) if v < 0)]) for t in tabs]
        G = lambda *u: Gt[sum((1 << i) for i, v in enumerate(u) if v < 0)]
        tt, n = compose(G, inner, sizes)
        lem = lemma_coeffs(G, inner, sizes); l1 = level1(tt, n)
        # constant inner blocks: true coefficient must be 0
        if l1 != lem: bad += 1
    print('A random compositions (200, arbitrary tables, constant blocks included): mismatches', bad)
    # AND(x, AND(y1,y2)) coefficient of x
    tt, n = compose(AND2, [ident, AND2], [1, 2]); print('A AND(x, AND(y1,y2)): coefficient of x =', level1(tt, n)[0])
    return ok and bad == 0

def P(n, k, u): return Fr(math.comb(n - u, k - u), math.comb(n, k)) if u <= k else Fr(0)
def partB():
    n, k = 7, 4; edges = list(itertools.combinations(range(n), 2)); ok = True
    for l in range(1, 7):
        best = Fr(0)
        for S in itertools.combinations(edges, l):
            v = len(set(a for e in S for a in e)); best = max(best, P(n, k, v))
        vmin = min(v for v in range(2, 8) if math.comb(v, 2) >= l)
        ok &= best == P(n, k, vmin)
        print('B l=%d vmin=%d brute %s formula %s' % (l, vmin, best, P(n, k, vmin)))
    for n, k, D in ((10**6, 32, 1), (10**6, 32, 2), (10**6, 32, 4), (10**6, 32, 16), (10**6, 251, 1), (10**4, 10, 1)):
        c = 4; lg = lambda u: sum(math.log10((k - i) / (n - i)) for i in range(u))
        first = math.log10(c * D) + lg(2)
        # controlled: sum over levels spanned by <= v vertices (worst level per vertex count, l = C(v,2)) <= 0.01 first order
        tot = 0.0; ctrl = 2
        for v in range(3, k + 1):
            tot += 10 ** min(300, math.comb(v, 2) * math.log10(c * D) + lg(v) - first)
            if tot <= 0.01: ctrl = v
            else: break
        full = math.comb(k, 2) * math.log10(c * D) + lg(k)
        mx = max(math.comb(v, 2) * math.log10(c * D) + lg(v) for v in range(2, k + 1))
        print('B n=%g k=%d D=%d: controlled up to v=%d; log10 term at full clique %.1f; max over v %.1f' % (n, k, D, ctrl, full, mx))
    return ok

def graph_setup(n):
    edges = list(itertools.combinations(range(n), 2)); idx = {e: i for i, e in enumerate(edges)}
    def emask(W):
        mk = 0
        for a, b in itertools.combinations(sorted(W), 2): mk |= 1 << idx[(a, b)]
        return mk
    return edges, idx, emask
def phi_brute(F, n, emask, ne):
    """phi(W) = E[F | E(W) present] - E F for all vertex subsets W (bitmask), exact"""
    tot = Fr(sum(F), 1 << ne); out = {}
    for Wm in range(1 << n):
        W = [i for i in range(n) if (Wm >> i) & 1]; mk = emask(W); c = bin(mk).count('1')
        out[Wm] = Fr(sum(F[g] for g in range(1 << ne) if g & mk == mk), 1 << (ne - c)) - tot
    return out
def psi_from_phi(phi, n):
    psi = dict(phi)
    for i in range(n):
        for U in range(1 << n):
            if (U >> i) & 1: psi[U] -= psi[U ^ (1 << i)]
    return psi
def wht(F, ne):
    a = list(F)
    for i in range(ne):
        for x in range(1 << ne):
            if not (x >> i) & 1:
                u, v = a[x], a[x | (1 << i)]; a[x], a[x | (1 << i)] = u + v, u - v
    return a
def partC():
    ok = True
    for n in (5, 6):
        edges, idx, emask = graph_setup(n); ne = len(edges)
        vs = [0] * (1 << ne)
        for S in range(1, 1 << ne):
            low = (S & -S).bit_length() - 1; a, b = edges[low]; vs[S] = vs[S & (S - 1)] | (1 << a) | (1 << b)
        for trial in range(2 if n == 5 else 1):
            F = [random.choice((1, -1)) for _ in range(1 << ne)]
            phi = phi_brute(F, n, emask, ne); psi = psi_from_phi(phi, n)
            h = wht(F, ne); four = {}
            for S in range(1, 1 << ne):
                four[vs[S]] = four.get(vs[S], 0) + h[S] * (-1) ** bin(S).count('1')
            e1 = max(abs(psi[U] - Fr(four.get(U, 0), 1 << ne)) for U in range(1 << n))
            e2 = 0
            for k in range(2, n):
                Ks = list(itertools.combinations(range(n), k))
                direct = sum(phi[sum(1 << i for i in K)] for K in Ks) / len(Ks)
                viaPsi = sum(psi[U] * P(n, k, bin(U).count('1')) for U in range(1 << n) if bin(U).count('1') >= 2)
                e2 = max(e2, abs(direct - viaPsi))
            ok &= (e1 == 0 and e2 == 0)
            print('C n=%d random F: Psi Moebius vs Fourier-by-vertex-set error %s; planted identity (all k) error %s' % (n, e1, e2))
    return ok

def phi_count(G, m):
    """phi(c) = E F(c + Bin(m-c,1/2)) - E F(Bin(m,1/2)), F = (-1)^G, as Fractions"""
    def ev(c): return Fr(sum(math.comb(m - c, j) * pm(G(c + j)) for j in range(m - c + 1)), 1 << (m - c))
    e0 = ev(0); return [ev(c) - e0 for c in range(m + 1)]
def delta(seq, j):
    return sum(math.comb(j, i) * (-1) ** (j - i) * seq[i] for i in range(j + 1))
def edgecount_F(n, J, Gtab):
    edges, idx, emask = graph_setup(n); ne = len(edges); jm = 0
    for e in J: jm |= 1 << idx[tuple(sorted(e))]
    return [pm(Gtab[bin(g & jm).count('1')]) for g in range(1 << ne)], emask, ne
def partD():
    n = 6; J = [(0, 1), (2, 3), (4, 5)]; m = 3; err = 0
    for tab in itertools.product((0, 1), repeat=m + 1):
        F, emask, ne = edgecount_F(n, J, tab); psi = psi_from_phi(phi_brute(F, n, emask, ne), n)
        ph = phi_count(lambda w: tab[w], m)
        for U in range(1 << n):
            pairs = [(U >> a) & 1 and (U >> b) & 1 for a, b in J]
            unionofpairs = all(((U >> a) & 1) == ((U >> b) & 1) for a, b in J)
            want = delta(ph, sum(pairs)) if unionofpairs and U else Fr(0)
            if psi[U] != want: err += 1
    print('D n=6, 3-edge matching, all 16 tables: lemma mismatches', err)
    ok = err == 0
    for n, k in ((10**4, 16), (10**6, 32)):
        rho = Fr(k * (k - 1), n * (n - 1))
        for D in (4, 8, 16):
            m = int(0.8 * D * D + 0.5); best = None
            # law of the number i of matched pairs inside a uniform k-set, by direct count (not by the lemma)
            law = []
            for i in range(min(m, k // 2) + 1):
                cnt = 0
                for s in range(0, min(m - i, k - 2 * i) + 1):
                    cnt += math.comb(m - i, s) * 2 ** s * math.comb(n - 2 * m, k - 2 * i - s)
                law.append(Fr(math.comb(m, i) * cnt, math.comb(n, k)))
            assert sum(law) == 1
            for c in range(2 * D):
                G = lambda w, c=c: int((w + c) % (2 * D) >= D)
                ph = phi_count(G, m)
                diff = sum(law[i] * ph[i] for i in range(len(law)))
                lem = [math.comb(m, j) * P(n, k, 2 * j) * delta(ph, j) for j in range(1, min(m, k // 2) + 1)]
                assert sum(lem) == diff
                if best is None or abs(diff) > abs(best[0]): best = (diff, lem[0], sum(abs(x) for x in lem[1:]), c)
            x = 2.0 * m * k * k / n / n
            print('D n=%g k=%d D=%d m=%d shift %d: diff/rho %.4f  j=1 term/rho %.4f  tail/rho %.1e  (bound 2x^2e^x/rho %.1e); lemma sum = direct count exactly'
                  % (n, k, D, m, best[3], best[0] / rho, best[1] / rho, best[2] / rho, 2 * x * x * math.exp(x) / float(rho)))
    return ok

def partE():
    n = 6; ok = True
    shapes = {'star m=4': [(0, 1), (0, 2), (0, 3), (0, 4)], 'clique r=4': list(itertools.combinations(range(4), 2)),
              'K_(2,3)': [(a, b) for a in (0, 1) for b in (2, 3, 4)], 'path P4 (control: general vanishing only)': [(0, 1), (1, 2), (2, 3)]}
    for name, J in shapes.items():
        m = len(J); err = 0
        for trial in range(4):
            tab = [random.randint(0, 1) for _ in range(m + 1)]
            F, emask, ne = edgecount_F(n, J, tab); psi = psi_from_phi(phi_brute(F, n, emask, ne), n)
            ph = phi_count(lambda w: tab[w], m)
            for U in range(1 << n):
                Us = [i for i in range(n) if (U >> i) & 1]
                covered = all(any((a == v and b in Us) or (b == v and a in Us) for a, b in J) for v in Us)
                if not covered or not Us: want = Fr(0)
                elif name.startswith('star'): want = delta(ph, len(Us) - 1)
                elif name.startswith('clique'): want = delta([ph[math.comb(s, 2)] for s in range(len(Us) + 1)], len(Us))
                elif name.startswith('K_'):
                    al = sum(1 for v in Us if v < 2); be = len(Us) - al
                    want = sum(math.comb(al, i) * math.comb(be, j) * (-1) ** (al - i + be - j) * ph[i * j] for i in range(al + 1) for j in range(be + 1))
                else: want = None
                if want is not None and psi[U] != want: err += 1
        ok &= err == 0
        print('E n=6 %-45s 4 random G: mismatches %d' % (name, err))
    def shape_rows(n, k, D, kind, size):
        rho = Fr(k * (k - 1), n * (n - 1)); best = None
        m = {'star': size, 'clique': math.comb(size, 2), 'K': size * size}[kind]
        for c in range(2 * D):
            ph = phi_count(lambda w: int((w + c) % (2 * D) >= D), m)
            if kind == 'star': terms = {t + 1: math.comb(size, t) * P(n, k, t + 1) * delta(ph, t) for t in range(1, min(size, k - 1) + 1)}
            elif kind == 'clique': terms = {u: math.comb(size, u) * P(n, k, u) * delta([ph[math.comb(s, 2)] for s in range(u + 1)], u) for u in range(2, min(size, k) + 1)}
            else:
                terms = {}
                for al in range(1, size + 1):
                    for be in range(1, size + 1):
                        if al + be > k: continue
                        ps = sum(math.comb(al, i) * math.comb(be, j) * (-1) ** (al - i + be - j) * ph[i * j] for i in range(al + 1) for j in range(be + 1))
                        terms[(al, be)] = math.comb(size, al) * math.comb(size, be) * P(n, k, al + be) * ps
            diff = sum(terms.values()); fo = m * rho * ph[1]
            tail = sum(abs(v) for key, v in terms.items() if key not in (2, (1, 1)))
            if best is None or abs(diff) > abs(best[0]): best = (diff, fo, tail, c)
        print('E n=%g k=%d D=%d %s size %d: diff/rho %.4f first order/rho %.4f tail/rho %.1e (shift %d)' % (n, k, D, kind, size, best[0] / rho, best[1] / rho, best[2] / rho, best[3]))
    for args in ((10**4, 16, 4, 'star', 13), (10**4, 16, 4, 'clique', 6), (10**4, 16, 4, 'K', 4), (10**4, 16, 8, 'star', 51),
                 (10**4, 16, 8, 'clique', 11), (10**4, 16, 8, 'clique', 16), (10**4, 16, 8, 'K', 7), (10**6, 32, 4, 'clique', 6), (10**6, 32, 4, 'K', 4)):
        shape_rows(*args)
    return ok

if __name__ == '__main__':
    parts = sys.argv[1:] or list('ABCDE'); res = {}
    for p in parts: res[p] = {'A': partA, 'B': partB, 'C': partC, 'D': partD, 'E': partE}[p]()
    print('summary:', res)
