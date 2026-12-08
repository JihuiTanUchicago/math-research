"""Round 1560: adversarial test of C1439 (high r3 forces large induced matchings).

Cubic P over F2 in N variables = set of 3-subsets (bitmasks).
arank(P) = -log2 E_{h} 2^{-rank B_h}, B_h[b][c] = sum_{a: {a,b,c} in P} h_a,
which is the exact analytic rank of the symmetric trilinear form of P.
nu_ind(P) = max number of pairwise disjoint monomials whose union contains
no other monomial of P.

Also checks INDUCED-TURAN: nu_ind >= m^2/(m+6X) for every matching M of size m,
X = number of monomials inside V(M) meeting >= 2 edges of M.
"""
import itertools, math, random, sys, time

def triples(N):
    return [(1 << a) | (1 << b) | (1 << c) for a, b, c in itertools.combinations(range(N), 3)]

def rank_rows(rows):
    r = 0
    rows = list(rows)
    for bit in range(64):
        piv = None
        for i in range(r, len(rows)):
            if rows[i] >> bit & 1:
                piv = i; break
        if piv is None:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        for i in range(len(rows)):
            if i != r and rows[i] >> bit & 1:
                rows[i] ^= rows[r]
        r += 1
    return r

def arank(P, N):
    # Ba[a] = matrix rows (list of N bitmasks) of the slice at a
    Ba = [[0] * N for _ in range(N)]
    for m in P:
        v = [i for i in range(N) if m >> i & 1]
        for a in v:
            b, c = [x for x in v if x != a]
            Ba[a][b] ^= 1 << c
            Ba[a][c] ^= 1 << b
    tot = 0.0
    cur = [0] * N
    prev = 0
    for g in range(1 << N):
        gray = g ^ (g >> 1)
        if g:
            a = (gray ^ prev).bit_length() - 1
            cur = [cur[i] ^ Ba[a][i] for i in range(N)]
        prev = gray
        tot += 2.0 ** (-rank_rows(cur))
    return -math.log2(tot / (1 << N))

def nu_ind(P, cap=99):
    S = set(P)
    L = sorted(S)
    best = 0
    def ok(chosen):
        U = 0
        for e in chosen:
            U |= e
        for g in L:
            if g & ~U == 0 and g not in chosen:
                return False
        return True
    def rec(start, chosen, used):
        nonlocal best
        if len(chosen) > best:
            best = len(chosen)
        if best >= cap:
            return
        for i in range(start, len(L)):
            e = L[i]
            if e & used:
                continue
            c2 = chosen + [e]
            if ok(c2):
                rec(i + 1, c2, used | e)
    rec(0, [], 0)
    return best

def nu_ind_le1(S):
    L = list(S)
    for i in range(len(L)):
        for j in range(i + 1, len(L)):
            e, f = L[i], L[j]
            if e & f:
                continue
            U = e | f
            bits = [k for k in range(64) if U >> k & 1]
            if not any(((1 << a) | (1 << b) | (1 << c)) in S and ((1 << a) | (1 << b) | (1 << c)) not in (e, f)
                       for a, b, c in itertools.combinations(bits, 3)):
                return False
    return True

def turan_check(P, trials=200, rng=random):
    """Check INDUCED-TURAN on random maximal matchings."""
    L = list(P)
    worst = None
    for _ in range(trials):
        rng.shuffle(L)
        M, used = [], 0
        for e in L:
            if not e & used:
                M.append(e); used |= e
        m = len(M)
        X = 0
        for g in L:
            if g & ~used == 0 and g not in M:
                X += 1
        lb = m * m / (m + 6 * X)
        nu = nu_ind(P)
        if nu + 1e-9 < lb:
            return ('FAIL', M, nu, lb)
        worst = lb if worst is None else max(worst, lb)
    return ('ok', worst)

if __name__ == '__main__':
    rng = random.Random(1560)
    t0 = time.time()
    # Part A: named families with nu_ind = 1
    for N in (7, 9, 11):
        T = triples(N)
        print('e3 N=%d arank=%.3f nu=%d' % (N, arank(T, N), nu_ind(T, 3)))
    for n in (3, 4):
        N = 3 * n
        P = [(1 << i) | (1 << (n + j)) | (1 << (2 * n + k)) for i in range(n) for j in range(n) for k in range(n)]
        print('Knnn n=%d arank=%.3f nu=%d' % (n, arank(P, N), nu_ind(P, 3)))
    # Part B: random cubics reference
    for N in (9, 11):
        T = triples(N)
        ar, nus = [], []
        for _ in range(5):
            P = [m for m in T if rng.random() < 0.5]
            ar.append(arank(P, N)); nus.append(nu_ind(P, 4))
        print('random N=%d arank=%s nu=%s' % (N, ['%.2f' % a for a in ar], nus))
    # Part C: hill climb max arank subject to nu_ind <= 1
    for N in (8, 9, 10, 11):
        T = triples(N)
        best_overall = 0
        for rep in range(3):
            S = set(T)  # e3 has nu_ind = 1
            cur = arank(S, N)
            for it in range(250 if N <= 9 else 120):
                m = rng.choice(T)
                S2 = set(S); S2 ^= {m}
                if not S2 or not nu_ind_le1(S2):
                    continue
                a = arank(S2, N)
                if a >= cur:
                    S, cur = S2, a
            best_overall = max(best_overall, cur)
        print('climb nu<=1 N=%d max arank=%.3f  (time %.0fs)' % (N, best_overall, time.time() - t0))
        sys.stdout.flush()
    # Part D: INDUCED-TURAN exact check on small random cubics
    fails = 0
    for N in (7, 8, 9):
        T = triples(N)
        for dens in (0.1, 0.3, 0.6):
            for _ in range(4):
                P = [m for m in T if rng.random() < dens]
                if not P:
                    continue
                r = turan_check(P, trials=20, rng=rng)
                if r[0] == 'FAIL':
                    fails += 1; print('FAIL', N, dens, r)
    print('INDUCED-TURAN fails:', fails, ' total time %.0fs' % (time.time() - t0))
