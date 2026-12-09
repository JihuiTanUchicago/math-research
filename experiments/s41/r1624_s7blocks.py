"""Round 1624 (F345): confirmation of audit run 131, finding R4 (SGEN Section 10 (i) / 14 for s >= 7).
s = 7, d0 = C(7,2) - 2 = 19, apex parts 5, 6, 7. For one row p1 and column p2 and fixed gamma, delta, chi:
mu(p1,p2) = sum over (v5, v6, v7) of det[A_tau; chi] on C = [19] - {i, l, k} (16 x 16), A_tau the 15 apex rows
alpha_t(p1 v_t), beta_t(p2 v_t), gamma_t(v_t), delta_t(v_t) (t = 5, 6, 7) and eta(v5 v6), eta(v5 v7), eta(v6 v7).
J_(v5 v6) := mu with alpha5 supported on v5 and alpha6 supported on v6. Test (m = 2): does J_(v5 v6) depend on
eta(v5 v7), eta(v6 v7) and alpha7(p1, .)? If yes, blocks J_(0 0) and J_(0 1) share the variables eta(0 v7), so the
blocks are not independent across pairs (the claim of SGEN Section 14 fails for s = 7, as the audit states)."""
import random, sys
sys.path.insert(0, '.')
from r1591_six import det2

D0 = 19

def det_chi(rows, chi, C):
    sub = []
    for r in rows + [chi]:
        s = 0
        for t, c in enumerate(C):
            s |= (r >> c & 1) << t
        sub.append(s)
    return det2(sub, len(C))

def mu(V, m, chi, C):
    a5, b5, c5, d5, a6, b6, c6, d6, a7, b7, c7, d7, e56, e57, e67 = V
    s = 0
    for v5 in range(m):
        for v6 in range(m):
            for v7 in range(m):
                rows = [a5[v5], b5[v5], c5[v5], d5[v5], a6[v6], b6[v6], c6[v6], d6[v6], a7[v7], b7[v7], c7[v7], d7[v7],
                        e56[v5][v6], e57[v5][v7], e67[v6][v7]]
                s ^= det_chi(rows, chi, C)
    return s

def rv(rng, m): return [rng.randrange(1 << D0) for _ in range(m)]
def rm(rng, m): return [[rng.randrange(1 << D0) for _ in range(m)] for _ in range(m)]

def _main():
    rng = random.Random(1624); m = 2
    dep = {'eta(v5 v7)': 0, 'eta(v6 v7)': 0, 'alpha7': 0, 'eta(other v5, v6)': 0}; trials = 0
    for _ in range(60):
        i, l, k = rng.sample(range(D0), 3); C = [t for t in range(D0) if t not in (i, l, k)]
        chi = 0
        for t in C:
            if rng.random() < 0.5: chi |= 1 << t
        if chi == 0: chi = 1 << C[0]
        V = [rv(rng, m) for _ in range(12)] + [rm(rng, m) for _ in range(3)]
        v5, v6 = 0, 0
        def J(W):
            X = list(W)
            X[0] = [W[0][t] if t == v5 else 0 for t in range(m)]
            X[4] = [W[4][t] if t == v6 else 0 for t in range(m)]
            return mu(X, m, chi, C)
        base = J(V); trials += 1
        W = [list(x) if not isinstance(x[0], list) else [r[:] for r in x] for x in V]
        W[13] = [r[:] for r in V[13]]; W[13][v5] = rv(rng, m); dep['eta(v5 v7)'] += J(W) != base
        W = [list(x) if not isinstance(x[0], list) else [r[:] for r in x] for x in V]
        W[14] = [r[:] for r in V[14]]; W[14][v6] = rv(rng, m); dep['eta(v6 v7)'] += J(W) != base
        W = [list(x) if not isinstance(x[0], list) else [r[:] for r in x] for x in V]
        W[8] = rv(rng, m); dep['alpha7'] += J(W) != base
        W = [list(x) if not isinstance(x[0], list) else [r[:] for r in x] for x in V]
        W[12] = [r[:] for r in V[12]]; W[12][1][1] = rng.randrange(1 << D0); W[12][1][0] = rng.randrange(1 << D0); W[12][0][1] = rng.randrange(1 << D0)
        dep['eta(other v5, v6)'] += J(W) != base
    print('trials', trials)
    for key, val in dep.items():
        print('J_(0 0) changed under perturbation of', key, ':', val, 'times')

if __name__ == '__main__':
    _main()
