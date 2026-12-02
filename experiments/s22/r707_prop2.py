# Round 707: which case ideals of r706_case2.py are killed by cheap zero/nonzero propagation (no Groebner)?
# State: each coordinate of each b-value and c-value vector is 0 (zero), 1 (nonzero) or None (unknown).
# Rules (all sound for any field): case zeroing (R154); every M_p nonzero on S_p (det != 0): for i in S_p some
# cell has b[i] != 0 and c[i] != 0; off-diagonal (j, k) of M_p: sum over the two cells of b[j] c[k] = 0, so a single
# possibly-nonzero term must vanish and a forced-nonzero term needs a possibly-nonzero partner term; rank-2
# groups: all four vectors nonzero and the two b's (two c's) independent; diagonal entries outside S_p vanish
# (same term rule). Contradiction => case killed.
import sys, ast, itertools
from collections import Counter
from r706_case2 import sdr
def cases_of(H):
    d = 1 + max(x[0] for x in H)
    opts = [(frozenset([i]), f) for i in range(d) for f in 'bc'] + [(frozenset(s), '') for s in itertools.combinations(range(d), 2)]
    seen = set(); out = []
    for O in itertools.product(opts, repeat=d):
        Ss = [o[0] for o in O]
        if not sdr(Ss): continue
        key = min(tuple((tuple(sorted(pi[i] for i in S)), f) for S, f in O) for pi in itertools.permutations(range(d)))
        if key in seen: continue
        seen.add(key); out.append(O)
    return out
class Contra(Exception): pass
def propagate(H, O):
    d = 1 + max(x[0] for x in H)
    st = {}
    def get(v): return st.get(v)
    def setv(v, val):
        old = st.get(v)
        if old is None: st[v] = val; return True
        if old != val: raise Contra
        return False
    G = [[x for x in H if x[0] == p] for p in range(d)]
    bv = lambda x, i: ('b', x[1], i); cv = lambda x, i: ('c', x[2], i)
    for p, o in enumerate(O):
        if o is None: continue
        S, f = o
        for x in G[p]:
            for i in range(d):
                if i in S: continue
                if len(S) == 2 or f == 'b': setv(bv(x, i), 0)
                if len(S) == 2 or f == 'c': setv(cv(x, i), 0)
    def term(x, j, k):   # status of b_x[j] c_x[k]: 0 zero, 1 nonzero, None unknown
        u, w = get(bv(x, j)), get(cv(x, k))
        if u == 0 or w == 0: return 0
        if u == 1 and w == 1: return 1
        return None
    def force_term_zero(x, j, k):
        u, w = get(bv(x, j)), get(cv(x, k))
        if u == 0 or w == 0: return False
        if u == 1 and w == 1: raise Contra
        if u == 1: return setv(cv(x, k), 0)
        if w == 1: return setv(bv(x, j), 0)
        return False
    changed = True
    while changed:
        changed = False
        for p, o in enumerate(O):
            if o is None: continue
            S, f = o
            g = G[p]
            for j in range(d):
                for k in range(d):
                    if j == k and j in S:
                        poss = [x for x in g if term(x, j, j) != 0]
                        if not poss: raise Contra
                        if len(poss) == 1:
                            changed |= setv(bv(poss[0], j), 1); changed |= setv(cv(poss[0], j), 1)
                        continue
                    ts = [term(x, j, k) for x in g]
                    nz = [x for x, t in zip(g, ts) if t != 0]
                    if len(nz) == 1: changed |= force_term_zero(nz[0], j, k)
            if len(S) == 2:
                for fac, idx in (('b', 1), ('c', 2)):
                    vecs = [[get((fac, x[idx], i)) for i in sorted(S)] for x in g]
                    for x, vec in zip(g, vecs):
                        if all(s == 0 for s in vec): raise Contra
                        unk = [i for i, s in zip(sorted(S), vec) if s != 0]
                        if len(unk) == 1: changed |= setv((fac, x[idx], unk[0]), 1)
                    sup = [tuple(i for i, s in zip(sorted(S), vec) if s != 0) for vec in vecs]
                    if len(sup[0]) == 1 and sup[0] == sup[1]: raise Contra   # both multiples of one e_i: dependent
                    if g[0][idx] == g[1][idx]: raise Contra                 # same value twice (excluded by linearity)
    return st
def hall_ok(Ss):
    # partial SDR check (bipartite matching) on assigned supports
    match = {}
    def aug(p, seen):
        for i in Ss[p]:
            if i in seen: continue
            seen.add(i)
            if i not in match or aug(match[i], seen): match[i] = p; return True
        return False
    return all(aug(p, set()) for p in range(len(Ss)) if Ss[p] is not None)
def alive_case(H):
    d = 1 + max(x[0] for x in H)
    opts = [(frozenset(s), '') for s in itertools.combinations(range(d), 2)] + [(frozenset([i]), f) for i in range(d) for f in 'bc']
    O = [None] * d
    def rec(p):
        if p == d: return True
        for o in opts:
            if p == 0 and min(o[0]) != 0: continue           # symmetry: group 0 uses output index 0
            O[p] = o
            if hall_ok([q[0] if q else None for q in O]):
                try:
                    propagate(H, O)
                    if rec(p + 1): return True
                except Contra: pass
            O[p] = None
        return False
    return rec(0)
