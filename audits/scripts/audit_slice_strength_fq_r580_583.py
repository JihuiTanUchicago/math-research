#!/usr/bin/env python3
"""Audit run 165: proofs/SLICE_STRENGTH_FQ_CLAUDE.md lines 539 to 588 (rounds 580 to 583).
Independent of experiments/s22/r58*.py (no LP / conic solver: exact branch and bound and
an exponentiated-gradient optimiser).  Standard library only."""
import itertools, math, random, sys
sys.setrecursionlimit(10000)

def graph_support(colour, edges):
    """R100 cell of an edge uv: vertex coordinates in the parts of u and v, private index in the third part."""
    S = []
    for (u, v) in edges:
        c = [None] * 3
        c[colour[u]] = ('v', u); c[colour[v]] = ('v', v)
        t = 3 - colour[u] - colour[v]
        assert colour[u] != colour[v]
        c[t] = ('p', u, v)
        S.append(tuple(c))
    return S

def power(S, T):
    return [tuple((a[i], b[i]) for i in range(3)) for a in S for b in T]

def dsum(S, m, tag='d'):
    return S + [((tag, i),) * 3 for i in range(m)]

def components(S):
    par = list(range(len(S)))
    def f(a):
        while par[a] != a:
            par[a] = par[par[a]]; a = par[a]
        return a
    seen = {}
    for k, c in enumerate(S):
        for i in range(3):
            key = (i, c[i])
            if key in seen: par[f(k)] = f(seen[key])
            else: seen[key] = k
    out = {}
    for k in range(len(S)): out.setdefault(f(k), []).append(S[k])
    return list(out.values())

def sc_conn(S):
    """exact minimum number of slices covering S (branch on the three slices of an uncovered cell)."""
    S = list(S)
    best = [len(S) + 1, None]
    def lb(rem):
        used = [set(), set(), set()]; n = 0
        for c in rem:
            if all(c[i] not in used[i] for i in range(3)):
                n += 1
                for i in range(3): used[i].add(c[i])
        return n
    def rec(rem, chosen):
        if not rem:
            if len(chosen) < best[0]: best[0] = len(chosen); best[1] = list(chosen)
            return
        if len(chosen) + lb(rem) >= best[0]: return
        # cell whose best slice covers most
        cnt = {}
        for c in rem:
            for i in range(3): cnt[(i, c[i])] = cnt.get((i, c[i]), 0) + 1
        c = min(rem, key=lambda c: max(cnt[(i, c[i])] for i in range(3)))
        for i in sorted(range(3), key=lambda i: -cnt[(i, c[i])]):
            rec([d for d in rem if d[i] != c[i]], chosen + [(i, c[i])])
    rec(S, [])
    return best[0]

def sc(S):
    return sum(sc_conn(C) for C in components(S))

def is_induced_matching(M, S):
    for i in range(3):
        if len({c[i] for c in M}) != len(M): return False
    A = [{c[i] for c in M} for i in range(3)]
    Ms = set(M)
    return all(c in Ms for c in S if all(c[i] in A[i] for i in range(3)))

def max_induced_matching(S, target=None, tries=2000, seed=1):
    """exact for |S| <= 20 (all subsets by DFS); otherwise randomised greedy up to 'target'."""
    S = list(S)
    if len(S) <= 20:
        best = []
        def rec(k, M):
            nonlocal best
            if len(M) + len(S) - k <= len(best): return
            if k == len(S):
                if is_induced_matching(M, S) and len(M) > len(best): best = list(M)
                return
            c = S[k]
            if all(c[i] != d[i] for d in M for i in range(3)): rec(k + 1, M + [c])
            rec(k + 1, M)
        rec(0, [])
        return best
    rng = random.Random(seed); best = []
    for _ in range(tries):
        order = S[:]; rng.shuffle(order); M = []
        for c in order:
            if all(c[i] != d[i] for d in M for i in range(3)) and is_induced_matching(M + [c], S): M.append(c)
        if len(M) > len(best): best = M
        if target and len(best) >= target: break
    return best

def Hs(S, P):
    out = []
    for i in range(3):
        m = {}
        for c, p in zip(S, P): m[c[i]] = m.get(c[i], 0.0) + p
        out.append(-sum(p * math.log2(p) for p in m.values() if p > 0))
    return out

def hstar(S, iters=6000):
    """max_P min_i H(P_i) by exponentiated gradient on a soft minimum, temperature annealed; lower bound by construction."""
    n = len(S); P = [1.0 / n] * n; best = min(Hs(S, P))
    for t in range(iters):
        beta = 5 + 200.0 * t / iters
        margs = []
        for i in range(3):
            m = {}
            for c, p in zip(S, P): m[c[i]] = m.get(c[i], 0.0) + p
            margs.append(m)
        H = [-sum(p * math.log2(p) for p in m.values() if p > 0) for m in margs]
        best = max(best, min(H))
        mn = min(H); w = [math.exp(-beta * (h - mn)) for h in H]; s = sum(w); w = [x / s for x in w]
        g = [sum(-w[i] * math.log2(max(margs[i][c[i]], 1e-300)) for i in range(3)) for c in S]
        eta = 0.5 / (1 + t ** 0.5)
        mg = max(g)
        P = [p * math.exp(eta * (x - mg)) for p, x in zip(P, g)]
        s = sum(P); P = [max(p / s, 1e-15) for p in P]; s = sum(P); P = [p / s for p in P]
    return best

def vc(edges):
    V = sorted({x for e in edges for x in e})
    for k in range(len(V) + 1):
        for C in itertools.combinations(V, k):
            Cs = set(C)
            if all(u in Cs or v in Cs for u, v in edges): return k

def path(k):  return {v: v % 3 for v in range(k + 1)}, [(i, i + 1) for i in range(k)]
def cycle(k): return {v: v % 3 for v in range(k)}, [(i, (i + 1) % k) for i in range(k)]

if __name__ == '__main__':
    col, E = path(4); T = graph_support(col, E)
    print('path tensor cells:', T)
    # tightness labels of the note
    lab = [{('v', 0): 0, ('p', 1, 2): 1, ('v', 3): 2}, {('v', 1): 0, ('p', 2, 3): -1, ('v', 4): 1},
           {('p', 0, 1): 0, ('v', 2): -1, ('p', 3, 4): -3}]
    print('tight labels sum to 0:', all(sum(lab[i][c[i]] for i in range(3)) == 0 for c in T),
          'injective:', all(len(set(l.values())) == len(l) for l in lab))
    T2 = power(T, T); T3 = power(T2, T)
    print('n=1: sc', sc(T), 'max induced matching', len(max_induced_matching(T)))
    M2 = max_induced_matching(T2)
    print('n=2: sc', sc(T2), 'max induced matching (exhaustive)', len(M2))
    M3 = max_induced_matching(T3, target=14)
    print('n=3: induced matching found', len(M3), 'verified', is_induced_matching(M3, T3), '; sc', sc(T3))
    # exact h* of the path tensor on the symmetric line t = 2a (auditor's hand proof)
    h = lambda t: 0 if t in (0, 1) else -t * math.log2(t) - (1 - t) * math.log2(1 - t)
    print('path h*: max_t min(1 + h(t)/2, h(t) + t) on a grid =',
          round(max(min(1 + h(t / 1000) / 2, h(t / 1000) + t / 1000) for t in range(1001)), 6))
    for k in range(2, 8):
        col, E = path(k); S = graph_support(col, E)
        print('path', k, 'edges: Q~ >=', round(2 ** hstar(S), 4), 'VC', vc(E))
    for k in (3, 6, 9, 12):
        col, E = cycle(k); S = graph_support(col, E)
        print('C%d: Q~ >=' % k, round(2 ** hstar(S), 4), ' formula (k/3) 2^h(1/3) =', round(k / 3 * 2 ** h(1 / 3), 4))
    K33 = graph_support({0: 0, 1: 0, 2: 0, 3: 1, 4: 1, 5: 1}, [(a, b) for a in range(3) for b in range(3, 6)])
    print('K33: Q~ >=', round(2 ** hstar(K33), 4))
    # R112 padding formula for n = 2
    col, E = path(4); A = graph_support(col, E)
    for m in (3, 7):
        P = dsum(A, m); print('m =', m, ': sc((A + <m>)^2) =', sc(power(P, P)), ' predicted', m * m + 2 * m * sc(A) + sc(power(A, A)))
    # n = 3 with m = 2: digits
    P = dsum(A, 2); P3 = power(power(P, P), P)
    print('m = 2, n = 3: sc =', sc(P3), ' predicted', 8 + 3 * 4 * 2 + 3 * 2 * 6 + 14)
    # squares, round 582 data
    for name, (col, E) in [('C3', cycle(3)), ('C6', cycle(6)), ('path5', path(5)), ('path6', path(6)), ('path8', path(8))]:
        S = graph_support(col, E); print(name, 'VC', vc(E), 'sc(Phi^2) =', sc(power(S, S)))
    # round 583: products
    (c1, E1), (c2, E2) = path(6), cycle(3)
    S1, S2 = graph_support(c1, E1), graph_support(c2, E2)
    print('P6 x P6:', sc(power(S1, S1)), ' C3 x C3:', sc(power(S2, S2)), ' P6 x C3:', sc(power(S1, S2)), '>= max(VC nu) =', max(3 * 1, 2 * 3))
