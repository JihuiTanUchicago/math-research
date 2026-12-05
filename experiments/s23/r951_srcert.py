# Round 951: slice-rank certificates for the gain. g(A) >= n - sr(<n> - S) for every image S of A (Q <= sr).
# sr_le(T, k): is sr(T) <= k over F2 (enumerate subspaces of dims summing to k).
import sys, itertools, time, numpy as np
from r949_gain import apply, unit
def subspaces_by_dim(n, maxd):
    out = {d: [] for d in range(maxd + 1)}; seen = set()
    vecs = [np.array(v) for v in itertools.product([0, 1], repeat=n)][1:]
    out[0].append(np.zeros((0, n), int)); 
    def span_key(B):
        S = set()
        for c in itertools.product([0, 1], repeat=len(B)):
            S.add(tuple((np.array(c) @ np.array(B)) % 2) if len(B) else tuple([0]*n))
        return frozenset(S)
    for d in range(1, maxd + 1):
        for B in itertools.combinations(vecs, d):
            k = span_key(B)
            if len(k) == 2 ** d and k not in seen: seen.add(k); out[d].append(np.array(B))
    return out
def annih(B, n):
    # basis of {x : B x = 0} over F2
    rows = [v for v in itertools.product([0, 1], repeat=n) if all(np.dot(b, v) % 2 == 0 for b in B)]
    # extract basis greedily
    basis = []; span = {tuple([0]*n)}
    for v in rows:
        if tuple(v) not in span:
            basis.append(np.array(v)); span |= {tuple((np.array(s) + np.array(v)) % 2) for s in span}
    return np.array(basis).reshape(len(basis), n)
CACHE = {}
def sr_le(T, k):
    n = T.shape
    for f in range(3):
        if (n[f], k) not in CACHE:
            sub = subspaces_by_dim(n[f], min(k, n[f]))
            CACHE[(n[f], k)] = {d: [annih(B, n[f]) for B in sub[d]] for d in sub}
    for d1 in range(k + 1):
        for d2 in range(k + 1 - d1):
            d3 = k - d1 - d2
            if d1 > n[0] or d2 > n[1] or d3 > n[2]: continue
            for P1 in CACHE[(n[0], k)][d1]:
                T1 = np.einsum('abc,ia->ibc', T, P1) % 2
                if not T1.any(): return True
                for P2 in CACHE[(n[1], k)][d2]:
                    T2 = np.einsum('ibc,jb->ijc', T1, P2) % 2
                    if not T2.any(): return True
                    for P3 in CACHE[(n[2], k)][d3]:
                        if not (np.einsum('ijc,kc->ijk', T2, P3) % 2).any(): return True
    return False
if __name__ == '__main__':
    # R138 tensor
    u=np.array([1,0,0,0,0]); v=np.array([1,0,1,1,1]); u2=np.array([0,0,1,0,1]); v2=np.array([0,1,1,0,1]); w=np.array([0,0,1,1,1]); w2=np.array([0,1,0,1,0])
    S = (np.einsum('a,b,c->abc',u,u2,w)+np.einsum('a,b,c->abc',u,v2,w2)+np.einsum('a,b,c->abc',v,u2,w2)) % 2
    A = (unit(5) + S) % 2
    T0=time.time()
    for k in range(2, 5): print('R138 A: sr <=', k, sr_le(A, k), round(time.time()-T0,1), flush=True)
