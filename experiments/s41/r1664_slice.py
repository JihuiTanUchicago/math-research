"""Round 1664 (R705): slice phases e(lt P3), lt = integer lift of a classical linear form l, P3 a degree-3 non-classical polynomial
(monomials x_S / 2^(j+1), |S| + j = 3 at the top, integer coefficients). T3 = third-derivative form of e(P3) (all entries).
Candidate: SL(l, T3)[abcd] = l_a T3[bcd] + l_b T3[acd] + l_c T3[abd] + l_d T3[abc]. Report: T - SL by index type, and test
whether T = SL + c l^4 or T = SL + (diagonal fix) holds."""
import itertools, random
import r1661_pairint as P

def form3(N, val):
    T = {}
    for idx in itertools.product(range(N), repeat=3):
        d = 0.0
        for eps in range(8):
            y = 0
            for t in range(3):
                if eps >> t & 1: y ^= 1 << idx[t]
            d += val(y) * (1 if bin(eps).count('1') % 2 == 0 else -1)
        T[idx] = 1 if abs(d % 1.0 - 0.5) < 1e-6 else 0
    return T

def run(N, trials, seed, mode='full'):
    P.N = N; rng = random.Random(seed)
    if mode == 'full': mons = [(S, 3 - len(S)) for k in (1, 2, 3) for S in itertools.combinations(range(N), k)]
    elif mode == 'classical': mons = [(S, 0) for k in (1, 2, 3) for S in itertools.combinations(range(N), k)]
    else: mons = [(S, j) for k in (1, 2, 3) for S in itertools.combinations(range(N), k) for j in range(4 - k) if (mode == 'lin' and k == 1) or (mode == 'quad' and k == 2)]
    stats = {}
    for _ in range(trials):
        l = [rng.randrange(2) for _ in range(N)]
        if not any(l): l[0] = 1
        coef = {m: rng.randrange(2 ** (m[1] + 1)) for m in mons}
        def P3(y):
            return sum(c / 2 ** (j + 1) for (S, j), c in coef.items() if all(y >> s & 1 for s in S))
        def lt(y): return sum(l[i] for i in range(N) if y >> i & 1) % 2
        T = P.form_of(lambda y: lt(y) * P3(y))
        T3 = form3(N, P3)
        for idx in itertools.product(range(N), repeat=4):
            sl = 0
            for t in range(4):
                rest = tuple(idx[u] for u in range(4) if u != t)
                sl ^= l[idx[t]] & T3[rest]
            k = len(set(idx)); key = (k, T[idx] ^ sl)
            stats[key] = stats.get(key, 0) + 1
    return stats

if __name__ == '__main__':
    for N, tr in ((4, 12), (5, 6)):
        for mode in ('full', 'classical', 'quad', 'lin'):
            st = run(N, tr, 1664 + N, mode)
            bad = {k: v for (k, b), v in st.items() if b}
            print('N =', N, 'P3 type', mode, 'mismatches of T versus SL by number of distinct indices:', bad)
