"""Audit run 143 (2026-12-09): independent checks for MILESTONE_B Sections 566 to 573 (R738 to R745).
Usage: python3 audits/scripts/audit_r1698_r1705_levels.py [A B C D E]   (all parts by default; under 1 minute)
 A  symmetric tables of degree <= D, N <= 64: level-1 max, ratio |sum|/(2 Pr[g=1]), level-2 max (R742 iv, R744)
 B  auditor lemma: level-2 optimum over ALL F2-quadratics is 21/8 (graph formula against brute force, N <= 6)
 C  n = 6, k = 3 tables of R739 and R743 (full Walsh-Hadamard transform on the 15 edges)
 D  n = 1000, k = 8 matching rows of R741 (exact law)
 E  composition rule of R745 (ii) and a counterexample to it for an unbalanced inner function
Plus-minus one units throughout (F = (-1)^f)."""
import sys, math, itertools
from fractions import Fraction as Fr

def sym_tables(D):
    """all symmetric g(w) of GF(2) degree <= D, as functions of w (lazy, via Lucas: C(w,j) mod 2 = [j subset w])"""
    for mask in range(1 << (D + 1)):
        yield mask
def gval(mask, w, D):
    v = 0
    for j in range(D + 1):
        if (mask >> j) & 1 and (j & w) == j: v ^= 1
    return v

def partA():
    for D in (1, 2, 3, 4, 8):
        b1 = (Fr(0), None); b2 = (Fr(0), None); br = (Fr(0), None)
        for N in range(1, 65):
            cb = [math.comb(N, w) for w in range(N + 1)]
            k1 = [N - 2 * w for w in range(N + 1)]
            k2 = [((N - 2 * w) ** 2 - N) // 2 for w in range(N + 1)]
            for mask in sym_tables(D):
                g = [gval(mask, w, D) for w in range(N + 1)]
                s1 = sum(cb[w] * (1 - 2 * g[w]) * k1[w] for w in range(N + 1))
                s2 = sum(cb[w] * (1 - 2 * g[w]) * k2[w] for w in range(N + 1))
                ones = sum(cb[w] * g[w] for w in range(N + 1))
                v1 = Fr(abs(s1), 2 ** N); v2 = Fr(abs(s2), 2 ** N)
                if v1 > b1[0]: b1 = (v1, (N, ''.join(map(str, g))))
                if v2 > b2[0]: b2 = (v2, (N, ''.join(map(str, g))))
                if ones:
                    r = Fr(abs(s1), 2 * ones)
                    if r > br[0]: br = (r, (N, ''.join(map(str, g))))
        print('A D=%d: level-1 max %.4f at N=%d g=%s | level-2 max %.4f at N=%d g=%s | max |sum|/(2 Pr[g=1]) = %s at N=%d g=%s'
              % (D, b1[0], b1[1][0], b1[1][1][:40], b2[0], b2[1][0], b2[1][1][:40], br[0], br[1][0], br[1][1][:20]))

def rank_f2(rows):
    rows = list(rows); r = 0
    while rows:
        p = rows.pop()
        if p:
            r += 1; low = p & -p
            rows = [x ^ p if x & low else x for x in rows]
    return r

def partB():
    """For a quadratic q of symplectic rank 2r the spectrum of (-1)^q is 2^-r on an affine subspace A of
    dimension 2r, and every affine subspace of even dimension occurs. Level-2 points of A = edges of a graph
    G; affine dimension of an edge set = rank of {v + v0}. So max L_(1,2) over quadratics on N variables
    = max over graphs G on N vertices of |E(G)| 2^(-ceil(affdim(E)/2)) subject to ceil(..)*2 <= N."""
    for N in (4, 5, 6):
        pairs = [(1 << i) | (1 << j) for i in range(N) for j in range(i + 1, N)]
        best = (Fr(0), None)
        for gm in range(1, 1 << len(pairs)):
            E = [pairs[i] for i in range(len(pairs)) if (gm >> i) & 1]
            a = rank_f2([e ^ E[0] for e in E[1:]]); r = (a + 1) // 2
            if 2 * r > N: continue
            v = Fr(len(E), 2 ** r)
            if v > best[0]: best = (v, len(E), a)
        print('B N=%d: graph formula max = %s (edges %d, affine dimension %d)' % (N, best[0], best[1], best[2]))
    # closed form: one component on M + 1 vertices
    nb = max((Fr(M * (M + 1) // 2, 2 ** ((M + 1) // 2)), M + 1) for M in range(1, 60))
    bp = max((Fr((M + 1) ** 2 // 4, 2 ** (M // 2)), M + 1) for M in range(1, 60))
    print('B closed form: complete graphs max %s at %d vertices; complete bipartite max %s at %d vertices' % (nb[0], nb[1], bp[0], bp[1]))
    # multi-component check of the two reductions used in the lemma (edges of a union <= edges of one component)
    ok = all(sum(m * (m + 1) // 2 for m in p) <= sum(p) * (sum(p) + 1) // 2 and sum((m + 1) ** 2 // 4 for m in p) <= (sum(p) + 1) ** 2 // 4
             for L in (2, 3, 4) for p in itertools.product(range(1, 9), repeat=L))
    print('B component reductions hold for up to 4 components of up to 9 vertices:', ok)

def wht(F):
    F = list(F); n = len(F); h = 1
    while h < n:
        for i in range(0, n, 2 * h):
            for j in range(i, i + h):
                a, b = F[j], F[j + h]; F[j], F[j + h] = a + b, a - b
        h *= 2
    return F

def partC():
    n, k = 6, 3
    edges = list(itertools.combinations(range(n), 2)); m = len(edges); eid = {e: i for i, e in enumerate(edges)}
    Ks = list(itertools.combinations(range(n), k)); kmask = [sum(1 << eid[e] for e in itertools.combinations(K, 2)) for K in Ks]
    rho = Fr(math.comb(k, 2), math.comb(n, 2)); size = 1 << m
    def count_fn(J, table):
        jm = [eid[tuple(sorted(e))] for e in J]
        return [1 - 2 * table[sum((g >> i) & 1 for i in jm)] for g in range(size)]
    tri = [sum(1 << eid[e] for e in itertools.combinations(T, 2)) for T in itertools.combinations(range(n), 3)]
    cases = [('MAJ3 triangle', count_fn([(0, 1), (0, 2), (1, 2)], [0, 0, 1, 1])),
             ('MAJ3 matching', count_fn([(0, 1), (2, 3), (4, 5)], [0, 0, 1, 1])),
             ('triangle parity', [1 - 2 * (sum(1 for t in tri if g & t == t) & 1) for g in range(size)])]
    K4 = list(itertools.combinations(range(4), 2)); M3 = [(0, 1), (2, 3), (4, 5), (0, 2), (1, 4), (3, 5)]
    for nm, J in (('K4', K4), ('matching+3', M3)):
        for c in range(8):
            cases.append(('wave c=%d %s' % (c, nm), count_fn(J, [1 if (w + c) % 8 >= 4 else 0 for w in range(7)])))
    worst2 = Fr(0); allok = True
    for name, F in cases:
        H = wht(F)                                    # H[S] = 2^m hat F(S)
        EF = Fr(H[0], size)
        deltas = []
        for km in kmask:                              # direct: E[F | E(K) present] - E F
            free = [i for i in range(m) if not (km >> i) & 1]
            tot = 0
            for sub in range(1 << len(free)):
                g = km
                for t, i in enumerate(free):
                    if (sub >> t) & 1: g |= 1 << i
                tot += F[g]
            deltas.append(Fr(tot, 1 << len(free)) - EF)
        diff = sum(deltas) / len(Ks)
        lev = {}
        for S in range(1, size):
            if H[S] == 0: continue
            l = bin(S).count('1'); p = Fr(sum(1 for km in kmask if km & S == S), len(Ks))
            if p: lev[l] = lev.get(l, Fr(0)) + Fr(H[S], size) * (-1) ** l * p
        ident = abs(diff - sum(lev.values()))
        l1 = -rho * Fr(sum(H[1 << i] for i in range(m)), size)
        L12 = Fr(sum(abs(H[(1 << i) | (1 << j)]) for i in range(m) for j in range(i + 1, m)), size)
        M2 = Fr(1, 20)
        ok = ident == 0 and lev.get(1, Fr(0)) == l1 and abs(lev.get(2, Fr(0))) <= M2 * L12
        allok &= ok; worst2 = max(worst2, abs(lev.get(2, Fr(0))))
        if not name.startswith('wave') or name in ('wave c=0 K4', 'wave c=2 K4', 'wave c=0 matching+3'):
            print('C %-22s diff %+.5f lvl1 %+.5f lvl2 %+.5f M2*L12 %.5f lvl>=3 %+.5f | Adv %.4f E|Delta| %.4f max %.4f nonzero %.3f'
                  % (name, diff, lev.get(1, 0), lev.get(2, 0), M2 * L12, sum(v for l, v in lev.items() if l >= 3),
                     abs(diff), sum(abs(d) for d in deltas) / len(Ks), max(abs(d) for d in deltas), sum(1 for d in deltas if d) / len(Ks)))
    print('C all %d cases: identity exact, level 1 = -rho sum hat F(e), |level 2| <= M2 L12: %s; largest |level 2| among them %.5f' % (len(cases), allok, worst2))

def law_match(n, k, m):
    tot = math.comb(n, k); out = []
    for j in range(m + 1):
        if 2 * j > k: out.append(Fr(0)); continue
        c = sum(math.comb(m - j, i) * 2 ** i * math.comb(n - 2 * m, k - 2 * j - i) for i in range(0, min(m - j, k - 2 * j) + 1))
        out.append(Fr(math.comb(m, j) * c, tot))
    return out

def partD():
    n, k = 1000, 8; rho = Fr(math.comb(k, 2), math.comb(n, 2))
    for D, mrange in ((2, range(1, 12)), (4, range(8, 20)), (8, range(46, 56))):
        best = (Fr(0),)
        for m in mrange:
            law = law_match(n, k, m); cb = [math.comb(m, w) for w in range(m + 1)]
            for mask in range(1 << (D + 1)):
                F = [1 - 2 * gval(mask, w, D) for w in range(m + 1)]
                null = Fr(sum(cb[w] * F[w] for w in range(m + 1)), 2 ** m)
                adv = Fr(0); ea = Fr(0)
                for a, pa in enumerate(law):
                    if not pa or a == 0: continue
                    r = m - a
                    d = Fr(sum(math.comb(r, c) * F[c + a] for c in range(r + 1)), 2 ** r) - null
                    adv += pa * d; ea += pa * abs(d)
                if ea > best[0]: best = (ea, abs(adv), m, ''.join(str((1 - x) // 2) for x in F))
        print('D n=1000 k=8 matching, D=%d: max E_K|Delta_K|/rho = %.4f, Adv/rho = %.4f, m = %d, g = %s' % (D, best[0] / rho, best[1] / rho, best[2], best[3][:32]))

def partE():
    def tt_fourier1(f, N):
        return [Fr(sum((1 - 2 * f(x)) * (1 - 2 * ((x >> i) & 1)) for x in range(1 << N)), 1 << N) for i in range(N)]
    maj = lambda a, b, c: (a & b) ^ (b & c) ^ (a & c)
    chain = lambda x: maj((x >> 3) & 1, (x >> 4) & 1, maj(x & 1, (x >> 1) & 1, (x >> 2) & 1))
    c = tt_fourier1(chain, 5)
    tt = sum(chain(x) << x for x in range(32))
    print('E MAJ3(x3, x4, MAJ3(x0, x1, x2)): truth table %08x, level-1 coefficients %s, sum %s' % (tt, [str(v) for v in c], sum(c)))
    # unbalanced inner function: G = x0 AND z, z := AND(y1, y2). Rule would give coefficient of x0 = hat G(e_0) = 1/2.
    G = lambda x: (x & 1) & ((x >> 1) & 1)
    comp = lambda x: (x & 1) & ((x >> 1) & 1) & ((x >> 2) & 1)
    print('E outer AND(x0, z): hat G(e_x0) = %s; after z := AND(y1, y2) the coefficient of x0 is %s (rule of R745 (ii) needs a balanced inner function or no outer level-2 mass)'
          % (tt_fourier1(G, 2)[0], tt_fourier1(comp, 3)[0]))

if __name__ == '__main__':
    parts = sys.argv[1:] or list('ABCDE')
    for p in parts: globals()['part' + p]()
