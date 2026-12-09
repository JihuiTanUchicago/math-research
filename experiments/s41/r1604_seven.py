"""Round 1604 (F335 check): for the 7-clique parity (top degree 12, types (3,4) and (4,3)), the coefficient of
h1(x0 g0) in the z_ac z_bd entry of D_h1..D_h10 P depends on the graph bit G_L[a,x1] of a SECOND L-apex x1,
through (4,3)-completions {a, b, x0, x1, c, d, g0}; so the independence across x-apices used in APEX-FACTOR (R636)
fails for s = 7. Vertices L = {a,b,x0,x1} = 0..3, R = {c,d,g0,g1} = 4..7."""
import itertools, random

def run(seed):
    rng = random.Random(seed)
    a, b, x0, x1 = 0, 1, 2, 3; c, d, g0, g1 = 4, 5, 6, 7
    L = [a, b, x0, x1]; R = [c, d, g0, g1]; V = L + R
    G = {}
    for u, v in itertools.combinations(V, 2):
        if (u in L) == (v in L): G[(u, v)] = 1
    cross = [(u, v) for u in L for v in R]; idx = {e: i for i, e in enumerate(cross)}
    def ed(u, v, z):
        if u > v: u, v = v, u
        if (u in L) != (v in L): return z >> idx[(u, v)] & 1
        return G[(u, v)]
    sevens = list(itertools.combinations(V, 7))
    def P(z):
        s = 0
        for f in sevens:
            pr = 1
            for u, v in itertools.combinations(f, 2):
                if not ed(u, v, z): pr = 0; break
            s ^= pr
        return s
    hs = [rng.randrange(1 << 16) for _ in range(10)]
    def coef():
        def Q(z):
            s = 0
            for T in range(1 << 10):
                w = z
                for i in range(10):
                    if T >> i & 1: w ^= hs[i]
                s ^= P(w)
            return s
        e = 1 << idx[(a, c)]; f = 1 << idx[(b, d)]
        return Q(e ^ f) ^ Q(e) ^ Q(f) ^ Q(0)
    def W():
        k0 = coef(); hs[0] ^= 1 << idx[(x0, g0)]; k1 = coef(); hs[0] ^= 1 << idx[(x0, g0)]
        return k0 ^ k1
    w_on = W()
    G[(a, x1)] = 0
    w_off = W()
    return w_on, w_off

if __name__ == '__main__':
    diff = 0; n = 0
    for s in range(12):
        on, off = run(1604 + s); n += 1; diff += on != off
        print('seed', s, 'W with G_L[a,x1] = 1:', on, ' with G_L[a,x1] = 0:', off)
    print('instances where W_(x0 g0) depends on the second apex bit G_L[a,x1]:', diff, 'of', n)
