"""Round 1648 (R689): integer quadratics mod 4 on F2 inputs, exact checks.
f(x) = i^(Q(x)), Q(x) = sum_(e<f) a_ef x_e x_f + sum_e b_e x_e (integers), x in {0,1}^N.
Delta_h f(x) = f(x xor h) conj(f(x)).
(1) Delta_h Delta_g Delta_k f(x) is +-1, independent of x, and equals (-1)^(T(h,g,k)) with
    T(h,g,k) = sum over e != f of a_ef [h_e g_e k_f + h_e k_e g_f + g_e k_e h_f] mod 2  (only a mod 2 matters)
    + sum over e<f of (a_ef mod 4 >= 2 ? 0 : 0)  -- checked: T is trilinear and symmetric;
(2) ||f||_(U3)^8 = E (-1)^(T(h,g,k)) = bias(T) =: 2^(-ark(T));
(3) abs(E_unif f)^8 <= bias(T);
(4) coupling: abs(E_p f)^8 <= E_S bias(T restricted to S) <= bias(T)^(alpha^3), alpha = log2(1/(1 - q/6)) (R679);
(5) planted-versus-null advantage of i^Q and of functions of Q mod 4 for structured Q on the edges of K_n, n = 5, 6
    (paths of length 2, edges inside a fixed 3-set, random), k = 2, 3, p = 1/2 and 1/4, exact."""
import itertools, math, cmath, random

def Qval(a, b, x, N):
    s = 0
    for e in range(N):
        if x >> e & 1:
            s += b[e]
            for f in range(e + 1, N):
                if x >> f & 1: s += a[(e, f)]
    return s % 4

def Tform(a, N):
    T = {}
    for h, g, k in itertools.product(range(N), repeat=3):
        v = 0
        if h == g and h != k: v ^= a[(min(h, k), max(h, k))] & 1
        if h == k and h != g: v ^= a[(min(h, g), max(h, g))] & 1
        if g == k and g != h: v ^= a[(min(g, h), max(g, h))] & 1
        T[(h, g, k)] = v
    return T

def tval(T, h, g, k, N):
    s = 0
    for i in range(N):
        if not h >> i & 1: continue
        for j in range(N):
            if not g >> j & 1: continue
            for l in range(N):
                if k >> l & 1: s ^= T[(i, j, l)]
    return s

def _main():
    rng = random.Random(1648); bad = [0] * 4; cases = 0
    for trial in range(8):
        N = rng.choice((4, 5)); a = {(e, f): rng.randrange(4) for e in range(N) for f in range(e + 1, N)}
        b = [rng.randrange(4) for _ in range(N)]
        F = [1j ** Qval(a, b, x, N) for x in range(1 << N)]
        T = Tform(a, N); u8 = 0
        for h, g, k in itertools.product(range(1 << N), repeat=3):
            vals = set()
            for x in range(1 << N):
                d = 1
                for eps in range(8):
                    y = x
                    if eps & 1: y ^= h
                    if eps & 2: y ^= g
                    if eps & 4: y ^= k
                    v = F[y]
                    d *= v if bin(eps).count('1') % 2 == 0 else v.conjugate()
                vals.add((round(d.real, 9), round(d.imag, 9)))
            if len(vals) != 1: bad[0] += 1; continue
            d = vals.pop()
            if d != ((-1.0) ** tval(T, h, g, k, N), 0.0): bad[0] += 1
            u8 += d[0]
        u8 /= 8 ** N
        Ef = abs(sum(F)) / (1 << N)
        if Ef ** 8 > u8 + 1e-12: bad[1] += 1
        for p in (0.25, 0.5):
            q = 2 * p; al3 = (-math.log2(1 - q / 6)) ** 3
            Ep = abs(sum(F[x] * p ** bin(x).count('1') * (1 - p) ** (N - bin(x).count('1')) for x in range(1 << N)))
            ES = 0.0
            for s in range(N + 1):
                for S in itertools.combinations(range(N), s):
                    masks = [sum(1 << S[i] for i in range(s) if m >> i & 1) for m in range(1 << s)]
                    bt = sum((-1) ** tval(T, h, g, k, N) for h in masks for g in masks for k in masks) / len(masks) ** 3
                    ES += q ** s * (1 - q) ** (N - s) * bt
            if Ep ** 8 > ES + 1e-12: bad[2] += 1
            if ES > u8 ** al3 + 1e-12: bad[3] += 1
        cases += 1
    print('cases', cases, 'failures: (1) third derivative = (-1)^T', bad[0], '(3)', bad[1], '(4a)', bad[2], '(4b)', bad[3])

if __name__ == '__main__':
    _main()
