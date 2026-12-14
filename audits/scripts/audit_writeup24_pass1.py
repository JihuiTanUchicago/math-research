"""Audit run 214 (write-up Section 24; R728 (i), R729/R730, R731, R732). Pure standard library.
New code, written without using experiments/s41/r1688_base.py, r1690_*.py, r1691_cliquedeg.py, r1692_fourier.py.

Part A  R731: GF(2) degree and number of monomials of 'G has a k-clique' and of the k-clique count parity, n <= 6.
Part B  R732: E_planted F - E_null F = sum_{S nonempty} hat F(S) (-1)^|S| Pr[S inside E(K)] at p = 1/2, and
        |difference| <= W(F) <= 2^(C(k,2)/2) (C(k,2)/C(n,2))^(1/2), for arbitrary 1-bounded F (random +-1 functions,
        random real functions in [-1, 1], low-degree phases), n = 5, 6.
Part C  R728 (i): Delta(S) formula against brute force (Walsh transform of the planted distribution) for ALL edge sets S,
        n = 5, 6, several k and p; bound |Delta(S)| <= 2 min(|S| C(k,2)/C(n,2), (1-2p)^(|S| - C(k,2))); exact s_1.
Part D  R730 (ii): restricted biases of DIAG and BLOCK forms by direct enumeration, against the closed forms
        (1 - q 2^-(D-1))^N and (1 - q^D (1 - b_D))^m, and the auditor inequality c_BLOCK <= q^D.
Part E  R729 / R730 (iii): the recursion tables (admissible degree) recomputed from the stated recursion.
"""
import itertools, math, random
from fractions import Fraction

def edges_of(n):
    E = list(itertools.combinations(range(n), 2))
    return E, {e: i for i, e in enumerate(E)}

def clique_masks(n, k):
    E, eid = edges_of(n)
    return [sum(1 << eid[e] for e in itertools.combinations(K, 2)) for K in itertools.combinations(range(n), k)]

def mobius(vals):
    a = list(vals); L = len(a); i = 1
    while i < L:
        for x in range(L):
            if x & i: a[x] ^= a[x ^ i]
        i <<= 1
    return a

def wht(vals):
    a = list(vals); L = len(a); i = 1
    while i < L:
        for x in range(0, L, i << 1):
            for y in range(x, x + i):
                u, v = a[y], a[y + i]; a[y], a[y + i] = u + v, u - v
        i <<= 1
    return a

def partA():
    print('Part A (R731)')
    for n, k in ((4, 3), (5, 3), (6, 3), (5, 4), (6, 4), (6, 5)):
        m = n * (n - 1) // 2; cl = clique_masks(n, k)
        f = [0] * (1 << m); par = [0] * (1 << m)
        for g in range(1 << m):
            c = sum(1 for K in cl if g & K == K)
            f[g] = 1 if c else 0; par[g] = c & 1
        A = mobius(f); P = mobius(par)
        dA = max(bin(x).count('1') for x in range(1 << m) if A[x]); dP = max(bin(x).count('1') for x in range(1 << m) if P[x])
        print('  n=%d k=%d: exists: degree %d of %d, %d monomials; count parity: degree %d, %d monomials (C(n,k) = %d)'
              % (n, k, dA, m, sum(A), dP, sum(P), math.comb(n, k)))

def partB():
    print('Part B (R732), p = 1/2')
    rng = random.Random(214)
    for n, k in ((5, 2), (5, 3), (5, 4), (6, 3), (6, 4)):
        m = n * (n - 1) // 2; L = 1 << m; cl = clique_masks(n, k); nK = len(cl)
        ck = k * (k - 1) // 2
        # Pr[S inside E(K)] for all S: count of K with S subset of E(K) (superset sums of indicator of the E(K))
        cnt = [0] * L
        for K in cl:
            s = K
            while True:
                cnt[s] += 1
                if s == 0: break
                s = (s - 1) & K
        bound = 2 ** (ck / 2) * math.sqrt(ck / m)
        tests = []
        tests.append(('random +-1', [rng.choice((-1, 1)) for _ in range(L)]))
        tests.append(('random real', [rng.uniform(-1, 1) for _ in range(L)]))
        # random polynomial of degree <= 3 phase
        mons = [sum(1 << i for i in c) for d in (1, 2, 3) for c in itertools.combinations(range(m), d)]
        chosen = [x for x in mons if rng.random() < 0.3]
        tests.append(('deg<=3 phase', [(-1) ** (sum(1 for c in chosen if g & c == c) & 1) for g in range(L)]))
        tests.append(('k-clique exists', [(-1) ** (1 if any(g & K == K for K in cl) else 0) for g in range(L)]))
        # extremal attempt: F = sign of the planted-minus-null likelihood difference
        dens = [0] * L
        for K in cl:
            for g in range(L): dens[g | K] += 1
        tests.append(('sign(planted - null)', [1 if dens[g] * L > nK * L else -1 for g in range(L)]))
        worst = 0.0; maxratio = 0.0
        for name, F in tests:
            null = sum(F) / L
            planted = sum(F[g | K] for K in cl for g in range(L)) / (L * nK)
            hat = [v / L for v in wht(F)]
            rhs = sum(hat[S] * (-1) ** bin(S).count('1') * cnt[S] / nK for S in range(1, L))
            W = sum(abs(hat[S]) * cnt[S] / nK for S in range(1, L))
            err = abs((planted - null) - rhs); worst = max(worst, err)
            assert err < 1e-12 and abs(planted - null) <= W + 1e-12 and W <= bound + 1e-12, (name, err, W, bound)
            maxratio = max(maxratio, W / bound)
            print('  n=%d k=%d %-22s diff %+.6f  W %.6f  bound %.6f' % (n, k, name, planted - null, W, bound))
        print('  n=%d k=%d: max identity error %.2e, max W/bound %.4f' % (n, k, worst, maxratio))
    # threshold of the degree-free bound: largest k with bound < 1 versus 2 sqrt(log2 n)
    for lg in (10, 100, 1000, 10 ** 4):
        k = 2
        while True:
            ck = (k + 1) * k // 2
            # log2 bound = ck/2 + (log2 ck - log2 C(n,2))/2, log2 C(n,2) ~ 2 lg - 1
            if ck / 2 + (math.log2(ck) - (2 * lg - 1)) / 2 >= 0: break
            k += 1
        print('  log2 n = %d: largest k with degree-free bound < 1 is %d; 2 sqrt(log2 n) = %.2f; 2 log2 n = %d' % (lg, k, 2 * math.sqrt(lg), 2 * lg))

def partC():
    print('Part C (R728 (i))')
    for n in (5, 6):
        m = n * (n - 1) // 2; L = 1 << m
        pc = [bin(x).count('1') for x in range(L)]
        for k in (2, 3, 4):
            cl = clique_masks(n, k); nK = len(cl); ck = k * (k - 1) // 2
            for p in (math.exp(-2), 0.25, 0.4, 0.5):
                # brute force: planted distribution as a vector, then Walsh transform
                w = [p ** pc[x] * (1 - p) ** (m - pc[x]) for x in range(L)]
                dist = [0.0] * L
                for K in cl:
                    for x in range(L): dist[x | K] += w[x] / nK
                bp = wht(dist); bn = wht(w)
                t = 1 - 2 * p; mx = 0.0; arg = 0; maxerr = 0.0; viol = 0
                for S in range(1, L):
                    brute = bp[S] - bn[S]
                    form = sum((-1) ** pc[S & K] * t ** (pc[S] - pc[S & K]) for K in cl) / nK - t ** pc[S]
                    maxerr = max(maxerr, abs(brute - form))
                    b1 = 2 * pc[S] * ck / m
                    b2 = 2 * t ** (pc[S] - ck) if (t > 0 or pc[S] > ck) else 2.0
                    if pc[S] == ck and t == 0: b2 = 2.0
                    if abs(form) > min(b1, b2) + 1e-12: viol += 1
                    if abs(form) > mx + 1e-12: mx = abs(form); arg = S
                assert maxerr < 1e-12 and viol == 0
                print('  n=%d k=%d p=%.4f: all %d sets, formula error %.1e, bound violations %d, s_1 = %.6f at |S| = %d (single edge value %.6f)'
                      % (n, k, p, L - 1, maxerr, viol, mx, pc[arg], (ck / m) * (2 - 2 * p)))

def bias_restricted(mons, D, idx):
    """Pr over h_1..h_(D-1) in F2^idx that T(h_1, .., h_(D-1), .) = 0 on idx; mons = list of index tuples (all orderings listed)."""
    pos = {v: i for i, v in enumerate(idx)}; n = len(idx)
    loc = [tuple(pos[v] for v in mon) for mon in mons if all(v in pos for v in mon)]
    if not loc: return Fraction(1)
    zero = 0
    for hs in itertools.product(range(1 << n), repeat=D - 1):
        lin = 0
        for mon in loc:
            if all(hs[j] >> mon[j] & 1 for j in range(D - 1)): lin ^= 1 << mon[D - 1]
        if lin == 0: zero += 1
    return Fraction(zero, (1 << n) ** (D - 1))

def partD():
    print('Part D (R730 (ii)), q = 1/2')
    q = Fraction(1, 2)
    for D, N in ((2, 6), (3, 6), (4, 4)):
        diag = [(i,) * D for i in range(N)]
        mblk = N // D
        block = [perm for t in range(mblk) for perm in itertools.permutations(range(t * D, t * D + D))]
        pdet = 1.0
        for i in range(1, D + 1): pdet *= 1 - 2.0 ** (-i)
        bD = 1 - 2 * pdet
        for name, mons in (('DIAG', diag), ('BLOCK', block)):
            full = bias_restricted(mons, D, list(range(N)))
            R = Fraction(0)
            for mask in range(1 << N):
                idx = [i for i in range(N) if mask >> i & 1]
                R += q ** len(idx) * (1 - q) ** (N - len(idx)) * bias_restricted(mons, D, idx)
            c = math.log(R) / math.log(full)
            if name == 'DIAG':
                pred_full = (1 - 2.0 ** (-(D - 1))) ** N; pred_R = (1 - float(q) * 2.0 ** (-(D - 1))) ** N
            else:
                pred_full = bD ** mblk; pred_R = (1 - float(q) ** D * (1 - bD)) ** mblk
            assert abs(float(full) - pred_full) < 1e-12 and abs(float(R) - pred_R) < 1e-12
            print('  D=%d N=%d %-5s bias %.6f restricted %.6f exponent c = %.4f (closed forms agree)  q^D = %.4f  a^D = %.5f'
                  % (D, N, name, float(full), float(R), c, float(q) ** D, math.log2(1 / (1 - float(q) / (2 * D))) ** D))
    # auditor inequality: c_BLOCK(D, q) = log(1 - q^D (1 - b_D)) / log(b_D) <= q^D for all D, q (convexity of t -> b^t)
    worst = 0.0
    for D in range(2, 13):
        pdet = 1.0
        for i in range(1, D + 1): pdet *= 1 - 2.0 ** (-i)
        b = 1 - 2 * pdet
        for qq in (0.05, 0.1, 0.25, 0.5, 0.75, 0.9, 0.99):
            c = math.log(1 - qq ** D * (1 - b)) / math.log(b)
            assert c <= qq ** D + 1e-15
            worst = max(worst, c / qq ** D)
    print('  c_BLOCK / q^D <= %.4f over D = 2..12 and q in {0.05, .., 0.99} (always <= 1); limit (1 - b)/ln(1/b) with b -> %.4f is %.4f' % (worst, b, (1 - b) / math.log(1 / b)))

def partE():
    print('Part E (R729, R730 (iii)): admissible degree, delta = 1/4, eps = 0.1')
    def dmax(lg, kind, half):
        # half = True: p = 1/2 bound G_D = 2^D log2(1/eps), U^D level delta0 = eps; False: R686 with q = 1, G_D = 2^(D-1) log2(1/eps)/a^D
        best = 1
        for D in range(2, 1200):
            Lv = math.log2(10.0); ok = True
            for d in range(D, 1, -1):
                if kind == 'one': K = 1.0
                else:
                    if half: l0 = Lv
                    else:
                        a = math.log2(1 / (1 - 1 / (2 * d))); l0 = 2 ** (d - 1) * Lv / a ** d / 2 ** d
                    K = l0 if kind == 'linear' else l0 * l0
                Lv = Lv + (d - 1) * K + d
                if Lv > lg: ok = False; break
            if ok: best = D
            else: break
        return best
    for half in (False, True):
        print('  ' + ('p = 1/2 bound (557.2)' if half else 'R686 bound, q = 1 (R729)'))
        for kind in ('linear', 'quadratic', 'one'):
            print('    K_D %-9s: ' % kind + ', '.join('log2 n = %g: %d' % (lg, dmax(lg, kind, half)) for lg in (10, 100, 1000, 10 ** 4, 10 ** 6)))
    print('  a^(-D), q = 1, D = 2..6: ' + ', '.join('%.1f' % (math.log2(1 / (1 - 1 / (2 * D))) ** (-D)) for D in range(2, 7)))

if __name__ == '__main__':
    partA(); partB(); partC(); partD(); partE()
