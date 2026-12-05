# Round 1086: exact tensor rank over F_2 by span search. R(S) <= r iff S (the A-slice space, matrices B x C)
# is contained in a space W of dimension r spanned by rank-one matrices; build W by adding rank-one matrices one at a time.
# Matrices are bitmasks of b*c bits; subspaces are kept in reduced row echelon form (canonical) for memoisation.
import itertools, sys, time
def rref(vecs):
    basis = []
    for v in vecs:
        for b in basis:
            if v ^ b < v: v ^= b
        if v:
            basis = [b ^ v if b ^ v < b else b for b in basis]
            basis.append(v)
    return tuple(sorted(basis))
def reduce(v, basis):
    for b in sorted(basis, reverse=True):
        if v ^ b < v: v ^= b
    return v
def rank_one(b, c):
    out = []
    for u in range(1, 1 << b):
        for w in range(1, 1 << c):
            m = 0
            for i in range(b):
                if u >> i & 1: m |= w << (i*c)
            out.append(m)
    return out
def spanned_by_rank_one(W, R1set):
    # W canonical basis; enumerate its elements, collect rank-one ones, check their span is W
    els = [0]
    for b in W: els += [e ^ b for e in els]
    r1 = [e for e in els if e in R1set]
    return len(rref(r1)) == len(W)
def rank_leq(S, r, R1, R1set):
    S = rref(S); seen = set()
    stack = [S]
    while stack:
        W = stack.pop()
        if len(W) == r:
            if spanned_by_rank_one(W, R1set): return True
            continue
        for X in R1:
            if reduce(X, W) == 0: continue
            W2 = rref(list(W) + [X])
            if W2 not in seen:
                seen.add(W2); stack.append(W2)
    return False
def mm_slices(n, m, p):
    # <n,m,p>: A = n x m matrices x, B = m x p matrices y, C = n x p outputs; slice for basis x = e_ij is the bilinear map
    # (y, z*) -> sum ... we use B x C matrix: entry (y-index (j,k), out-index (i,k)) = 1
    slices = []
    for i in range(n):
        for j in range(m):
            M = 0
            for k in range(p):
                row = j*p + k; col = i*p + k
                M |= 1 << (row*(n*p) + col)
            slices.append(M)
    return slices, m*p, n*p
if __name__ == "__main__":
    S, b, c = mm_slices(2, 2, 2); R1 = rank_one(b, c); R1s = set(R1)
    for r in [6, 7]:
        t = time.time(); print(f"<2,2,2>: rank <= {r}? {rank_leq(S, r, R1, R1s)} ({time.time()-t:.1f}s)", flush=True)
