"""Round 1708 (R748): vertex Moebius decomposition of the planted difference at p = 1/2, n = 7.
Psi(U) = sum over S with vertex set exactly U of hat F(S) (-1)^abs(S) = sum over W subset U of (-1)^(abs(U)-abs(W)) phi(W),
phi(W) = E[F | E(W) present] - E F. Identity: E_K Delta_K = sum over abs(U) >= 2 of Psi(U) Pr[U subset K].
Checks the identity and the Moebius form, then tabulates mean and max abs(Psi(U)) by u = abs(U) for several F, with a short
hill climb over degree-2 polynomials maximizing the mean abs(Psi) at u = 4."""
import itertools, random
import numpy as np
from math import comb

n = 7
edges = list(itertools.combinations(range(n), 2)); m = len(edges); eid = {e: i for i, e in enumerate(edges)}
N = 2 ** m
g = np.arange(N, dtype=np.int64)
vmask_of_edge = np.array([(1 << a) | (1 << b) for a, b in edges], dtype=np.int64)
# vertex set of each edge subset S (as a 7-bit mask) and sign (-1)^abs(S)
vs = np.zeros(N, dtype=np.int64); pc = np.zeros(N, dtype=np.int64)
for i in range(m):
    bit = (g >> i) & 1
    vs |= bit * vmask_of_edge[i]; pc += bit
sign = 1.0 - 2.0 * (pc & 1)
emask_of_vset = [sum(1 << eid[e] for e in itertools.combinations([v for v in range(n) if (W >> v) & 1], 2)) for W in range(2 ** n)]

def wht(a):
    a = a.copy(); h = 1
    while h < len(a):
        a = a.reshape(-1, 2 * h); x = a[:, :h].copy(); y = a[:, h:].copy(); a[:, :h] = x + y; a[:, h:] = x - y; a = a.reshape(-1); h *= 2
    return a / len(a)

def psi_of(F):
    Fh = wht(F); Fh[0] = 0.0
    return np.bincount(vs, weights=Fh * sign, minlength=2 ** n)

def eval_poly(monos):
    f = np.zeros(N, dtype=np.int8)
    for mo in monos: f ^= ((g & mo) == mo).astype(np.int8)
    return 1.0 - 2.0 * f

def stats(psi):
    out = {}
    for u in range(2, n + 1):
        vals = np.abs([psi[U] for U in range(2 ** n) if bin(U).count('1') == u])
        out[u] = (vals.mean(), vals.max())
    return out

def main():
    rng = random.Random(1708)
    # identity checks on one function
    F = eval_poly([(1 << eid[(0, 1)]) | (1 << eid[(2, 3)]), (1 << eid[(0, 1)]) | (1 << eid[(4, 5)]), (1 << eid[(2, 3)]) | (1 << eid[(4, 5)])])
    psi = psi_of(F); mu = F.mean()
    phi = np.array([F[(g & emask_of_vset[W]) == emask_of_vset[W]].mean() - mu for W in range(2 ** n)])
    moeb = np.array([sum((-1) ** (bin(U).count('1') - bin(W).count('1')) * phi[W] for W in range(2 ** n) if (W & U) == W) for U in range(2 ** n)])
    print('Moebius form error: %.2e' % np.abs(moeb - psi).max())
    for k in (3, 4):
        planted = np.mean([F[g | emask_of_vset[sum(1 << v for v in K)]].mean() for K in itertools.combinations(range(n), k)])
        pred = sum(psi[U] * comb(n - bin(U).count('1'), k - bin(U).count('1')) / comb(n, k) for U in range(2 ** n) if 2 <= bin(U).count('1') <= k)
        print('k=%d identity error: %.2e' % (k, abs((planted - mu) - pred)))
    cases = [('MAJ3 matching', F)]
    J = [(0, 1), (2, 3), (4, 5), (0, 2), (1, 4), (3, 6)]
    w = sum(((g >> eid[e]) & 1) for e in J)
    cases.append(('square wave D=4 on 6 edges', 1.0 - 2.0 * (((w + 2) % 8) >= 4)))
    for t in range(2):
        cases.append(('random quadratic #%d' % t, eval_poly([(1 << a) | (1 << b) for a, b in itertools.combinations(range(m), 2) if rng.random() < 0.5] + [1 << a for a in range(m) if rng.random() < 0.5])))
    for t in range(2):
        cub = [sum(1 << x for x in rng.sample(range(m), 3)) for _ in range(60)] + [(1 << a) | (1 << b) for a, b in itertools.combinations(range(m), 2) if rng.random() < 0.3]
        cases.append(('random cubic #%d' % t, eval_poly(cub)))
    # hill climb (degree 2) maximizing mean abs(Psi) at u = 4
    q2 = [(1 << a) | (1 << b) for a, b in itertools.combinations(range(m), 2)] + [1 << a for a in range(m)]
    cache = {}
    cur = set(rng.sample(q2, 5)); f = eval_poly(cur)
    def obj(F): return stats(psi_of(F))[4][0]
    val = obj(f)
    for step in range(60):
        mo = rng.choice(q2); f2 = f * (1.0 - 2.0 * ((g & mo) == mo))
        v2 = obj(f2)
        if v2 >= val: f, val = f2, v2; cur ^= {mo}
    cases.append(('hill-climbed quadratic (u=4 mean)', f))
    print('%-36s ' % 'F' + ' '.join('u=%d mean/max     ' % u for u in range(2, n + 1)))
    for name, Fc in cases:
        st = stats(psi_of(Fc))
        print('%-36s ' % name + ' '.join('%.4f/%.4f' % st[u] for u in range(2, n + 1)))

if __name__ == '__main__':
    main()
