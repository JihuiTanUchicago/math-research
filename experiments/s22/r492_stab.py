"""Stabilizer of a cubic T in Lambda^3 F2^6 by backtracking on images of basis vectors (trilinear values must match)."""
import numpy as np, itertools
def omega_table(T):
    W = np.zeros((64, 64, 64), dtype=np.uint8)
    u = np.arange(64)
    U, V, X = np.meshgrid(u, u, u, indexing='ij')
    for (a, b, c) in T:
        bit = lambda M, i: (M >> i) & 1
        det = (bit(U,a)*(bit(V,b)*bit(X,c) ^ bit(V,c)*bit(X,b)) ^ bit(U,b)*(bit(V,a)*bit(X,c) ^ bit(V,c)*bit(X,a))
               ^ bit(U,c)*(bit(V,a)*bit(X,b) ^ bit(V,b)*bit(X,a))) & 1
        W ^= det.astype(np.uint8)
    return W
def stabilizer(T):
    W = omega_table(T); Tset = set(T); out = []
    def tv(i, j, k): return 1 if tuple(sorted((i, j, k))) in Tset else 0
    def span_has(vs, v):
        rows = []
        for x in vs + [v]:
            for r in rows:
                if x ^ r < x and x >> (r.bit_length() - 1) & 1: x ^= r
            if not x: return True
            rows.append(x); rows.sort(reverse=True)
        return False
    def rec(g):
        k = len(g)
        if k == 6: out.append(tuple(g)); return
        for v in range(1, 64):
            if span_has(g, v): continue
            ok = True
            for i in range(k):
                for j in range(i + 1, k):
                    if W[g[i], g[j], v] != tv(i, j, k): ok = False; break
                if not ok: break
            if ok: rec(g + [v])
    rec([]); return out

def random_stab_elements(T, count, seed=0):
    import random
    rng = random.Random(seed); W = omega_table(T); Tset = set(T); out = []
    def tv(i, j, k): return 1 if tuple(sorted((i, j, k))) in Tset else 0
    def indep(vs, v):
        rows = []
        for x in vs + [v]:
            for r in rows:
                if x >> (r.bit_length() - 1) & 1: x ^= r
            if not x: return False
            rows.append(x); rows.sort(reverse=True)
        return True
    def rec(g):
        k = len(g)
        if k == 6: return tuple(g)
        cand = list(range(1, 64)); rng.shuffle(cand)
        for v in cand:
            if not indep(g, v): continue
            if all(W[g[i], g[j], v] == tv(i, j, k) for i in range(k) for j in range(i + 1, k)):
                r = rec(g + [v])
                if r: return r
        return None
    while len(out) < count: out.append(rec([]))
    return out
def act_form(c, g):                  # f(x) = c.x  ->  f(gx): bit i = parity(c & g_i)
    return sum((bin(c & g[i]).count('1') & 1) << i for i in range(6))
