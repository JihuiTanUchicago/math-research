"""Round 1654 (R695): non-classical cubic phases F = e(C/2 + Q/4 + L/8) on N = 4, 5 variables, exact data.
For each F: abs(E F); U3 norm u = bias(T_F)^(1/8) (R693); m2 = max over all degree-2 non-classical phases
G = e(L'/4 + B'/2) (all L' in (Z/4)^N, all classical quadratics B') of abs(E F conj(G)).
Checks: m2 <= u (trivial direction, U3 is invariant under multiplication by a degree-2 phase and abs(E) <= U3);
reports the inverse exponent log(m2)/log(u) (an inverse theorem asserts m2 >= c(u)), and whether
abs(E F) >= 1/2 forces m2 = 1 (F itself a degree-2 phase times a constant) at these sizes."""
import itertools, math, random, sys
import numpy as np
sys.path.insert(0, '.')
from r1652_mixed import phase, Tf, biasT

def deg2_table(N):
    X = np.array([[x >> i & 1 for i in range(N)] for x in range(1 << N)], dtype=np.int64)
    pairs = list(itertools.combinations(range(N), 2))
    P = np.array([X[:, e] * X[:, f] for e, f in pairs], dtype=np.int64).T if pairs else np.zeros((1 << N, 0), dtype=np.int64)
    Ls = np.array(list(itertools.product(range(4), repeat=N)), dtype=np.int64)
    Bs = np.array(list(itertools.product(range(2), repeat=len(pairs))), dtype=np.int64)
    lin = (X @ Ls.T) % 4
    quad = (P @ Bs.T) % 2
    return lin, quad

def _main():
    rng = random.Random(1654); out = []; bad = 0
    for N in (4, 5):
        lin, quad = deg2_table(N)
        for t in range(8 if N == 4 else 5):
            C = set(m for m in itertools.combinations(range(N), 3) if rng.random() < [0.0, 0.3, 0.7][t % 3])
            Q = {p: rng.randrange(4) for p in itertools.combinations(range(N), 2)}
            L = [rng.randrange(8) for _ in range(N)]
            F = np.array([phase(C, Q, L, x, N) for x in range(1 << N)])
            T = Tf(C, Q, L, N); u = biasT(T, list(range(N))) ** 0.125
            m2 = 0.0
            for j in range(lin.shape[1]):
                G = (1j) ** lin[:, j]
                v = np.abs((F * np.conj(G))[:, None] * ((-1.0) ** quad)).mean(axis=0) if False else np.abs(((F * np.conj(G))[:, None] * ((-1.0) ** quad)).mean(axis=0))
                m2 = max(m2, float(v.max()))
            if m2 > u + 1e-9: bad += 1
            EF = abs(F.mean())
            expo = math.log(m2) / math.log(u) if u < 1 - 1e-12 and m2 < 1 - 1e-12 else float('nan')
            out.append((N, len(C), round(EF, 4), round(u, 4), round(m2, 4), expo))
    for r in out: print('N %d |C| %d abs(E F) %.4f U3 %.4f max deg-2 corr %.4f log(m2)/log(U3) %s' % (r[0], r[1], r[2], r[3], r[4], 'nan' if r[5] != r[5] else '%.2f' % r[5]))
    print('trivial-direction failures (m2 > U3):', bad)

if __name__ == '__main__':
    _main()
