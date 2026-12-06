# Round 1249: exact moment expansion of the planted-vs-random defect for functions of the whole graph (n = 6).
# Planted: given xi in {0,1}^n (iid Bernoulli(a)), pairs independent with q_e = p' + (1-p') xi_u xi_v; random: G(n, p),
# p = p' + (1-p') a^2.  defect = sum_{S} ghat_p(S) sigma^-|S| E prod_{e in S} (q_e - p).
# D2 = cherry (order-2) part = (1-p')^2 a^3 (1-a) sigma^-2 sum_{cherries {e,f}} ghat(e,f).
# Also checks the PL1-type bound |D2| <= (1-p')^2 a^3 (1-a)/(2 sigma^2) * sum_v |phi_v''| with phi_v'' computed exactly,
# and reports D2/defect.
import itertools, numpy as np
n = 6; V = range(n); E = list(itertools.combinations(V, 2)); m = len(E)
eid = {e: i for i, e in enumerate(E)}
G = ((np.arange(2**m)[:, None] >> np.arange(m)) & 1).astype(np.int8)
def adj(gr): 
    A = np.zeros((n, n), bool)
    for i, (u, v) in enumerate(E):
        if gr[i]: A[u, v] = A[v, u] = True
    return A
As = [adj(gr) for gr in G]
def has_tri(A): return any(A[u,v] and A[v,w] and A[u,w] for u,v,w in itertools.combinations(V,3))
def has_k4(A): return any(all(A[x,y] for x,y in itertools.combinations(S,2)) for S in itertools.combinations(V,4))
funcs = {
 'triangle': np.array([has_tri(A) for A in As], float),
 'K4': np.array([has_k4(A) for A in As], float),
 'maxdeg>=4': np.array([A.sum(1).max() >= 4 for A in As], float),
 'edges>=8': (G.sum(1) >= 8).astype(float),
 'tri_or_deg5': np.array([has_tri(A) or A.sum(1).max() >= 5 for A in As], float),
}
def prob(g, qvec):
    w = np.prod(np.where(G == 1, qvec, 1 - qvec), axis=1)
    return (g * w).sum()
import sys
for (pp, a) in ([(0.3, 0.3), (0.5, 0.2), (0.2, 0.5)] if len(sys.argv) < 2 else [(0.3, 0.02), (0.3, 0.01), (0.3, 0.005)]):
    p = pp + (1 - pp) * a * a; s = np.sqrt(p * (1 - p))
    w0 = np.prod(np.where(G == 1, p, 1 - p), axis=1)
    chi = (G - p) / s
    for name, g in funcs.items():
        planted = 0.0
        for xi in itertools.product([0, 1], repeat=n):
            pr = np.prod([a if x else 1 - a for x in xi])
            q = np.array([pp + (1 - pp) * xi[u] * xi[v] for (u, v) in E])
            planted += pr * prob(g, q)
        defect = planted - (g * w0).sum()
        D2 = 0.0; phisum = 0.0
        for v in V:
            star = [eid[tuple(sorted((v, u)))] for u in V if u != v]
            cs = 0.0
            for e, f in itertools.combinations(star, 2):
                cs += (g * chi[:, e] * chi[:, f] * w0).sum()
            D2 += cs
            phisum += abs(2 * cs / s**2)          # |phi_v''(p)| = 2 |sum_{cherries at v} ghat| / sigma^2
        D2 *= (1 - pp)**2 * a**3 * (1 - a) / s**2
        T3 = 0.0
        for u, v, x in itertools.combinations(V, 3):
            T3 += (g * chi[:, eid[(u, v)]] * chi[:, eid[(v, x)]] * chi[:, eid[(u, x)]] * w0).sum()
        D3 = (1 - pp)**3 * (a**3 - 3*a**5 + 2*a**6) / s**3 * T3
        print(f"p'={pp} a={a} {name:12s} defect={defect:+.6e} D2={D2:+.6e} D2/defect={D2/defect if defect else float('nan'):+.4f} D3tri={D3:+.6e} (D2+D3tri)/defect={(D2+D3)/defect:+.4f} "
              f"bound(sum_v|phi_v''|)={(1-pp)**2*a**3*(1-a)/2*phisum:.6e}", flush=True)
