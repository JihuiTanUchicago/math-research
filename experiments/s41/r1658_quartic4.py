"""Round 1658 (R699): fourth-derivative forms of non-classical quartic phases over F2, exact.
H = e(D/2 + C/4 + Q/8 + L/16), D classical quartic (monomials of 4 distinct variables), C integer cubic (monomials of 3
distinct variables), Q integer quadratic (pairs), L integer linear. Delta^4 H = (-1)^T with T symmetric 4-linear.
(1) Delta_h1..h4 H(x) is +-1 and independent of x (N = 4, all h, all x);
(2) the entries of T: T[abcd] (distinct) = D_abcd mod 2; T[aabc] = T[abbc] = T[abcc] = C_abc mod 2 (a,b,c distinct);
    T[aaab] = T[aabb] = T[abbb] = Q_ab mod 2; T[aaaa] = L_a mod 2 (QUARTIC-REALIZATION; the degree-4 analogue of
    balanced); checked against the computed T for random H;
(3) basis-free form: T(x,x,y,z) = T(y,y,x,z) = T(z,z,x,y) and T(x,x,x,y) = T(x,x,y,y) = T(x,y,y,y) for all x, y, z
    (checked on the forms of (2), N = 4)."""
import itertools, math, cmath, random

N = 4

def Hval(D, C, Q, L, x):
    v = 0.0
    for m in D:
        if all(x >> i & 1 for i in m): v += 0.5
    for m, c in C.items():
        if all(x >> i & 1 for i in m): v += c / 4
    for m, c in Q.items():
        if all(x >> i & 1 for i in m): v += c / 8
    for i in range(N):
        if x >> i & 1: v += L[i] / 16
    return cmath.exp(2j * math.pi * v)

def fourth(H, hs, x):
    d = 1
    for eps in range(16):
        y = x
        for t in range(4):
            if eps >> t & 1: y ^= hs[t]
        d *= H[y] if bin(eps).count('1') % 2 == 0 else H[y].conjugate()
    return d

def Tval(T, vs):
    s = 0
    for idx in itertools.product(range(N), repeat=4):
        if T[idx] and all(vs[t] >> idx[t] & 1 for t in range(4)): s ^= 1
    return s

def predicted(D, C, Q, L):
    T = {}
    for idx in itertools.product(range(N), repeat=4):
        ms = sorted(idx); distinct = sorted(set(idx))
        if len(distinct) == 4: v = 1 if tuple(distinct) in D else 0
        elif len(distinct) == 3: v = C.get(tuple(distinct), 0) & 1
        elif len(distinct) == 2: v = Q.get(tuple(distinct), 0) & 1
        else: v = L[distinct[0]] & 1
        T[idx] = v
    return T

def _main():
    rng = random.Random(1658); bad = [0, 0, 0]
    for trial in range(6):
        D = set(m for m in itertools.combinations(range(N), 4) if rng.random() < 0.5)
        C = {m: rng.randrange(4) for m in itertools.combinations(range(N), 3)}
        Q = {m: rng.randrange(8) for m in itertools.combinations(range(N), 2)}
        L = [rng.randrange(16) for _ in range(N)]
        H = [Hval(D, C, Q, L, x) for x in range(1 << N)]
        T = predicted(D, C, Q, L)
        for hs in itertools.product(range(1 << N), repeat=4):
            want = (-1) ** Tval(T, hs)
            for x in range(1 << N):
                if abs(fourth(H, hs, x) - want) > 1e-9: bad[0] += 1; break
        for x, y, z in itertools.product(range(1 << N), repeat=3):
            a = Tval(T, (x, x, y, z)); b = Tval(T, (y, y, x, z)); c = Tval(T, (z, z, x, y))
            if not (a == b == c): bad[1] += 1
        for x, y in itertools.product(range(1 << N), repeat=2):
            a = Tval(T, (x, x, x, y)); b = Tval(T, (x, x, y, y)); c = Tval(T, (x, y, y, y))
            if not (a == b == c): bad[2] += 1
    print('(1)+(2) fourth derivative = (-1)^T with predicted entries: failures', bad[0])
    print('(3) basis-free identities: T(x,x,y,z) symmetric failures', bad[1], '; T(x,x,x,y) = T(x,x,y,y) = T(x,y,y,y) failures', bad[2])

if __name__ == '__main__':
    _main()
