"""Round 1664: fit the slice correction T(e(lt P3)) - SL(l, T3) against REAL(S(l l^T, B)) (+ optionally l^4),
where B[c][d] = (s * D_c D_d P3 (x0)) mod 2 (F2 derivatives, c = d allowed), for scales s in {2, 4, 8} and base points x0 = 0."""
import itertools, random
import r1661_pairint as P
from r1664_slice import form3

def realS(N, B, B2):
    def S(i, j, k, l):
        v = 0
        for (p, q), (r, s) in (((i, j), (k, l)), ((i, k), (j, l)), ((i, l), (j, k))):
            v ^= (B[p][q] & B2[r][s]) ^ (B2[p][q] & B[r][s])
        return v
    T = {}
    for idx in itertools.product(range(N), repeat=4):
        k = len(set(idx))
        if k == 4: T[idx] = S(*idx)
        elif k == 3:
            a = [v for v in set(idx) if idx.count(v) == 2][0]; b, c = sorted(v for v in set(idx) if v != a)
            T[idx] = S(a, a, b, c) ^ S(b, b, a, c) ^ S(c, c, a, b)
        elif k == 2:
            a, b = sorted(set(idx)); T[idx] = S(a, a, b, b)
        else: T[idx] = 0
    return T

def run(N, trials, seed):
    P.N = N; rng = random.Random(seed)
    mons = [(S, 3 - len(S)) for k in (1, 2, 3) for S in itertools.combinations(range(N), k)]
    ok = {}
    for _ in range(trials):
        l = [rng.randrange(2) for _ in range(N)]
        if not any(l): l[0] = 1
        coef = {m: rng.randrange(2 ** (m[1] + 1)) for m in mons}
        P3 = lambda y: sum(c / 2 ** (j + 1) for (S, j), c in coef.items() if all(y >> s & 1 for s in S))
        lt = lambda y: sum(l[i] for i in range(N) if y >> i & 1) % 2
        T = P.form_of(lambda y: lt(y) * P3(y)); T3 = form3(N, P3)
        corr = {}
        for idx in itertools.product(range(N), repeat=4):
            sl = 0
            for t in range(4):
                sl ^= l[idx[t]] & T3[tuple(idx[u] for u in range(4) if u != t)]
            corr[idx] = T[idx] ^ sl
        L = [[l[i] & l[j] for j in range(N)] for i in range(N)]
        for s in (2, 4, 8):
            def dd(c, d):
                v = P3(0) - P3(1 << c) - P3(1 << d) + P3((1 << c) ^ (1 << d))
                return int(round(s * v)) % 2
            B = [[dd(c, d) for d in range(N)] for c in range(N)]
            R = realS(N, L, B)
            for add4 in (0, 1):
                fit = all(corr[idx] == R[idx] ^ (add4 & l[idx[0]] & l[idx[1]] & l[idx[2]] & l[idx[3]]) for idx in corr)
                ok[(s, add4)] = ok.get((s, add4), 0) + fit
    return ok

if __name__ == '__main__':
    for N, tr in ((4, 12), (5, 6)):
        print('N =', N, 'trials', tr, 'exact fits per (scale, add l^4):', run(N, tr, 1664 + N))
