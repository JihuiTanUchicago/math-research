"""Round 1611 (R653): the discrete derivative of analytic rank under coordinate deletion.
For trilinear T on F2^N and a(S) the restricted analytic rank:
(1) max over forms of Delta(T) = sum over v of (a([N]) - a([N] - {v})) / a([N])   (hill climbing, N = 3..6);
(2) set-function shape: counts of submodularity and supermodularity violations of S -> a(S) over all pairs
    S in S1, v not in S1 (exhaustive per form, random forms N = 4, 5);
(3) exact references: single monomial (Delta = 3), diagonal (Delta = 1)."""
import random, math, sys
sys.path.insert(0, '.')
from r1601_bootstrap import table, rand_T

def delta_ratio(tab, N):
    full = (1 << N) - 1; A = tab[full]
    if A < 1e-9: return None
    return sum(A - tab[full & ~(1 << v)] for v in range(N)) / A

def climb(N, rng, iters):
    best = 0; bestT = None
    for st in range(3):
        T = rand_T(N, rng, rng.choice([0.05, 0.1, 0.2]))
        tab = table(T, N); r = delta_ratio(tab, N) or 0
        for _ in range(iters):
            a, i, j = rng.randrange(N), rng.randrange(N), rng.randrange(N)
            T[a][i][j] ^= 1
            t2 = table(T, N); r2 = delta_ratio(t2, N)
            if r2 is not None and r2 >= r: r = r2
            else: T[a][i][j] ^= 1
        if r > best: best = r; bestT = [[row[:] for row in sl] for sl in T]
    return best, bestT

def modularity(T, N):
    tab = table(T, N); sub = sup = 0; tot = 0
    for S in range(1 << N):
        for S1 in range(1 << N):
            if S & ~S1: continue
            for v in range(N):
                if S1 >> v & 1: continue
                d0 = tab[S | 1 << v] - tab[S]; d1 = tab[S1 | 1 << v] - tab[S1]
                tot += 1
                if d1 > d0 + 1e-9: sub += 1     # violates submodularity
                if d1 < d0 - 1e-9: sup += 1     # violates supermodularity
    return sub, sup, tot

def _main():
    rng = random.Random(1611)
    mono = [[[1 if (a, i, j) == (0, 1, 2) else 0 for j in range(3)] for i in range(3)] for a in range(3)]
    diag = [[[1 if a == i == j else 0 for j in range(4)] for i in range(4)] for a in range(4)]
    print('(3) monomial Delta', round(delta_ratio(table(mono, 3), 3), 4), ' diagonal N=4 Delta', round(delta_ratio(table(diag, 4), 4), 4))
    for N, it in ((3, 300), (4, 300), (5, 150), (6, 40)):
        b, T = climb(N, rng, it)
        print('(1) N', N, 'max Delta found', round(b, 4))
    cnt = [0, 0, 0]; forms = 0
    for _ in range(20):
        N = rng.choice([4, 5]); T = rand_T(N, rng, rng.choice([0.1, 0.3]))
        s, p, t = modularity(T, N); forms += 1
        cnt[0] += s > 0; cnt[1] += p > 0; cnt[2] += (s > 0 and p > 0)
    print('(2) of', forms, 'random forms: not submodular', cnt[0], '; not supermodular', cnt[1], '; neither', cnt[2])

if __name__ == '__main__':
    _main()

def schedule(N, lamN):
    """lambda_k for k = N..1 with lambda_(k-1) - (2^(3 lambda_(k-1)) - 1)/(k ln 2) = lambda_k (bisection)."""
    lam = {N: lamN}
    for k in range(N, 3, -1):
        lo, hi = lam[k], math.log(k / 3) / math.log(8)
        if hi <= lo: break
        for _ in range(200):
            mid = (lo + hi) / 2
            if mid - (2 ** (3 * mid) - 1) / (k * math.log(2)) < lam[k]: lo = mid
            else: hi = mid
        if hi - (2 ** (3 * hi) - 1) / (k * math.log(2)) < lam[k] - 1e-12: break
        lam[k - 1] = hi
    return lam

def check_lemma(rng, forms=25):
    """(a) C1478 for every restriction T|S; (b) E over |S| = k of 2^(-lambda_k a(S)) <= 2^(-lambda_N a([N]))."""
    badA = badB = 0; cases = 0
    for _ in range(forms):
        N = rng.choice([4, 5, 6]); T = rand_T(N, rng, rng.choice([0.05, 0.15, 0.3]))
        tab = table(T, N); full = (1 << N) - 1
        for S in range(1, 1 << N):
            aS = tab[S]
            loss = sum(aS - tab[S & ~(1 << v)] for v in range(N) if S >> v & 1)
            if loss > 3 * aS + 1e-9: badA += 1
        lam = schedule(N, 0.05)
        for k in lam:
            sets = [S for S in range(1 << N) if bin(S).count('1') == k]
            E = sum(2 ** (-lam[k] * tab[S]) for S in sets) / len(sets)
            cases += 1
            if E > 2 ** (-lam[N] * tab[full]) + 1e-12: badB += 1
    return badA, badB, cases

if __name__ == '__main__':
    a, b, c = check_lemma(random.Random(16110))
    print('(4) C1478 violations over all restrictions of 25 forms:', a, '; supermartingale conclusion violations', b, 'of', c)
