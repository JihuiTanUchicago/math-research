"""Round 1666 (R707): basis-free slice phases.
(1) GL(N, F2) equivariance: for a degree-4 phase P and invertible A, T_(P o A)[abcd] = T_P(A e_a, A e_b, A e_c, A e_d) (multilinear extension of the entries).
(2) For a classical linear form l and a degree-3 non-classical P3: T(e(lt P3)) vanishes on (ker l)^4, and in coordinates with l = y_1 it is
    sum over top monomials y_S/2^(j+1) of P3 o A^(-1) with 1 not in S of E_(S union {1}) (a single realizable slice; no pair pieces)."""
import itertools, random
import r1661_pairint as P

def rand_poly(N, deg, rng):
    return {(V, i): rng.randrange(2 ** (i + 1)) for k in range(1, deg + 1) for V in itertools.combinations(range(N), k) for i in range(0, deg - k + 1)}

def ev(poly, y):
    return sum(c / 2 ** (i + 1) for (V, i), c in poly.items() if all(y >> v & 1 for v in V))

def apply(A, y, N):
    x = 0
    for r in range(N):
        if bin(A[r] & y).count('1') % 2: x |= 1 << r
    return x

def rand_inv(N, rng):
    while True:
        A = [rng.randrange(1, 2 ** N) for _ in range(N)]
        rows = A[:]; r = 0; basis = []
        for x in rows:
            for b in basis: x = min(x, x ^ b)
            if x: basis.append(x)
        if len(basis) == N: return A

def col(A, a, N):
    return [(A[r] >> a) & 1 for r in range(N)]

def multi(T, hs, N):
    v = 0
    for idx in itertools.product(range(N), repeat=4):
        if T[idx] and all(hs[t][idx[t]] for t in range(4)): v ^= 1
    return v

def main():
    rng = random.Random(1666)
    N = 4; P.N = N; bad = 0; tot = 0
    for _ in range(8):
        poly = rand_poly(N, 4, rng); A = rand_inv(N, rng)
        T = P.form_of(lambda y: ev(poly, y)); TA = P.form_of(lambda y: ev(poly, apply(A, y, N)))
        for idx in itertools.product(range(N), repeat=4):
            tot += 1; bad += TA[idx] != multi(T, [col(A, idx[t], N) for t in range(4)], N)
    print('(1) N = 4 equivariance mismatches:', bad, 'of', tot)
    for N in (4, 5):
        P.N = N; badk = 0; tk = 0; bada = 0; ta = 0
        for _ in range(6):
            l = [rng.randrange(2) for _ in range(N)]
            if not any(l): l[0] = 1
            P3 = rand_poly(N, 3, rng)
            lt = lambda y: sum(l[i] for i in range(N) if y >> i & 1) % 2
            T = P.form_of(lambda y: lt(y) * ev(P3, y))
            ker = [[(h >> i) & 1 for i in range(N)] for h in range(2 ** N) if sum(l[i] for i in range(N) if h >> i & 1) % 2 == 0]
            for hs in itertools.product(ker, repeat=4):
                tk += 1; badk += multi(T, list(hs), N)
            # adapted coordinates: x = M y with l(M y) = y_1, i.e. first column of M has l = 1, other columns in ker l
            while True:
                M = rand_inv(N, rng)
                cols = [col(M, a, N) for a in range(N)]
                lv = [sum(l[r] * cols[a][r] for r in range(N)) % 2 for a in range(N)]
                if lv == [1] + [0] * (N - 1): break
            Ty = P.form_of(lambda y: lt(apply(M, y, N)) * ev(P3, apply(M, y, N)))
            for idx in itertools.product(range(N), repeat=4):
                ta += 1
                if Ty[idx] and 0 not in idx: bada += 1
                if Ty[idx] and set(idx) == {0}: bada += 1
        print('(2) N =', N, 'nonzero values on (ker l)^4:', badk, 'of', tk, '; adapted-coordinate entries outside E_(S union {1}) pattern:', bada, 'of', ta)

if __name__ == '__main__':
    main()
