"""Round 1652 (R693): single non-classical cubic phases F = e(C/2 + Q/4 + L/8) on F2 inputs, exact checks.
(1) Delta_h Delta_g Delta_k F(x) = (-1)^(T_F(h,g,k)) for all x, T_F = T_C + T_Q + T_L, with
    T_C the symmetric trilinear form of the classical cubic C, T_Q as in R689, T_L(h,g,k) = sum_e c_e h_e g_e k_e;
(2) abs(E F)^8 <= ||F||_(U3)^8 = bias(T_F);
(3) abs(E_p F)^8 <= E_S bias(T_F restricted to S) <= bias(T_F)^(alpha^3), alpha = log2(1/(1 - q/6));
(4) planting: fixing a set E of coordinates to 1 gives a phase of the same type whose T is T_F restricted to the rest.
Random C (cubic monomials), Q (integer pairs mod 4), L (integers mod 8); N = 4, 5."""
import itertools, math, cmath, random

def phase(C, Q, L, x, N):
    v = 0.0
    for m in C:
        if all(x >> i & 1 for i in m): v += 0.5
    for (e, f), a in Q.items():
        if x >> e & 1 and x >> f & 1: v += a / 4
    for e in range(N):
        if x >> e & 1: v += L[e] / 8
    return cmath.exp(2j * math.pi * v)

def Tf(C, Q, L, N):
    T = {}
    for h, g, k in itertools.product(range(N), repeat=3):
        v = 0
        if len({h, g, k}) == 3 and tuple(sorted((h, g, k))) in C: v ^= 1
        if h == g and h != k: v ^= Q.get((min(h, k), max(h, k)), 0) & 1
        if h == k and h != g: v ^= Q.get((min(h, g), max(h, g)), 0) & 1
        if g == k and g != h: v ^= Q.get((min(g, h), max(g, h)), 0) & 1
        if h == g == k: v ^= L[h] & 1
        T[(h, g, k)] = v
    return T

def tval(T, h, g, k, idx):
    s = 0
    for i in idx:
        if not h >> i & 1: continue
        for j in idx:
            if not g >> j & 1: continue
            for l in idx:
                if k >> l & 1: s ^= T[(i, j, l)]
    return s

def biasT(T, idx):
    masks = [sum(1 << idx[i] for i in range(len(idx)) if m >> i & 1) for m in range(1 << len(idx))]
    return sum((-1) ** tval(T, h, g, k, idx) for h in masks for g in masks for k in masks) / len(masks) ** 3

def _main():
    rng = random.Random(1652); bad = [0] * 5; n = 0
    for trial in range(10):
        N = rng.choice((4, 5))
        C = set(m for m in itertools.combinations(range(N), 3) if rng.random() < 0.4)
        Q = {p: rng.randrange(4) for p in itertools.combinations(range(N), 2)}
        L = [rng.randrange(8) for _ in range(N)]
        F = [phase(C, Q, L, x, N) for x in range(1 << N)]
        T = Tf(C, Q, L, N); full = list(range(N))
        for h, g, k in itertools.product(range(1 << N), repeat=3):
            want = (-1) ** tval(T, h, g, k, full)
            for x in range(1 << N):
                d = 1
                for eps in range(8):
                    y = x
                    if eps & 1: y ^= h
                    if eps & 2: y ^= g
                    if eps & 4: y ^= k
                    d *= F[y] if bin(eps).count('1') % 2 == 0 else F[y].conjugate()
                if abs(d - want) > 1e-9: bad[0] += 1; break
        bT = biasT(T, full)
        if abs(sum(F) / (1 << N)) ** 8 > bT + 1e-12: bad[1] += 1
        for p in (0.25, 0.5):
            q = 2 * p; al3 = (-math.log2(1 - q / 6)) ** 3
            Ep = abs(sum(F[x] * p ** bin(x).count('1') * (1 - p) ** (N - bin(x).count('1')) for x in range(1 << N)))
            ES = sum(q ** s * (1 - q) ** (N - s) * biasT(T, list(S)) for s in range(N + 1) for S in itertools.combinations(full, s))
            if Ep ** 8 > ES + 1e-12: bad[2] += 1
            if ES > bT ** al3 + 1e-12: bad[3] += 1
        E1 = set(rng.sample(full, 2)); rest = [i for i in full if i not in E1]
        G = [F[x] for x in range(1 << N) if all(x >> i & 1 for i in E1)]
        Grest = {x: F[x] for x in range(1 << N) if all(x >> i & 1 for i in E1)}
        for h, g, k in itertools.product([sum(1 << rest[i] for i in range(len(rest)) if m >> i & 1) for m in range(1 << len(rest))], repeat=3):
            want = (-1) ** tval(T, h, g, k, rest)
            x = sum(1 << i for i in E1)
            d = 1
            for eps in range(8):
                y = x
                if eps & 1: y ^= h
                if eps & 2: y ^= g
                if eps & 4: y ^= k
                d *= Grest[y] if bin(eps).count('1') % 2 == 0 else Grest[y].conjugate()
            if abs(d - want) > 1e-9: bad[4] += 1
        n += 1
    print('cases', n, 'failures (1)', bad[0], '(2)', bad[1], '(3a)', bad[2], '(3b)', bad[3], '(4)', bad[4])

if __name__ == '__main__':
    _main()
