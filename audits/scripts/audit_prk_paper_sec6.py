#!/usr/bin/env python3
"""Audit run 183: papers/partition_rank_hardness.tex, Section 6 (lines 201 to 262).
 T1  R107 / R109, combinatorial core: for random 3-partite 3-uniform hypergraphs in the class of R109
     (part g = 3: every z-vertex is private or carries at most one edge without a private x- or y-coordinate),
     min over exact zero sets S of x,y-coordinates with |L(c)| != 1 for all c of |S| + #{c : |L(c)| >= 2}
     equals VC(H); and the adjustment procedure of the proof (swap c for a coordinate of its single
     surviving edge) terminates with a nonempty piece of codimension VC(H).
 T2  R107 with brute-force point counts: N - log_p #Z(F_p) lies in [VC - n log_p 2, VC + n log_p(p/(p-1))]
     is NOT claimed by the paper for this class; we only check #Z(F_p) <= 2^n p^(N - VC) (each piece is a
     graph over a subset of a torus), p = 2, 3.
 T3  Nemhauser-Trotter reduction used in the auditor repair of R104 / R105 (UG case): for 3-coloured graphs,
     a half-integral LP optimum gives V = V1 + Vhalf + V0 with VC(G) = |V1| + VC(G[Vhalf]) and
     VC(G[Vhalf]) >= |Vhalf|/2 (LP solved exactly through the bipartite double cover).
 T4  Remark F038: Levi-Civita support is an antichain, slice cover number 3, and #{x cross y = 0}(F_p) = (p^3-1)(p+1)+... (count).
"""
import itertools, random
random.seed(1830)

def rand_H():
    nx, ny, nz = random.randint(1, 3), random.randint(1, 3), random.randint(1, 3)
    E = set()
    for _ in range(random.randint(1, 6)):
        E.add((random.randrange(nx), random.randrange(ny), random.randrange(nz)))
    E = sorted(E)
    # add private coordinates to make it of class R109 with g = 3
    out = []
    for e in E:
        r = random.random()
        if r < .35: out.append((('px', e), e[1], e[2]))
        elif r < .7: out.append((e[0], ('py', e), e[2]))
        elif r < .8: out.append((e[0], e[1], ('pz', e)))
        else: out.append(e)
    return out

def in_class(E):
    degx, degy, degz = {}, {}, {}
    for a, b, c in E:
        degx[a] = degx.get(a, 0) + 1; degy[b] = degy.get(b, 0) + 1; degz[c] = degz.get(c, 0) + 1
    for c in degz:
        if degz[c] == 1: continue
        bad = sum(1 for (a, b, cc) in E if cc == c and degx[a] > 1 and degy[b] > 1)
        if bad > 1: return False
    return True

def vc(E):
    verts = sorted({('x', a) for a, b, c in E} | {('y', b) for a, b, c in E} | {('z', c) for a, b, c in E}, key=repr)
    for r in range(len(verts) + 1):
        for C in itertools.combinations(verts, r):
            Cs = set(C)
            if all(('x', a) in Cs or ('y', b) in Cs or ('z', c) in Cs for a, b, c in E): return r, Cs
    return None

def T1():
    n_ok = 0; n_adj = 0
    while n_ok < 400:
        E = rand_H()
        if not in_class(E): continue
        xy = sorted({('x', a) for a, b, c in E} | {('y', b) for a, b, c in E}, key=repr)
        if len(xy) > 12: continue
        zs = sorted({c for a, b, c in E}, key=repr)
        best = 10**9
        for mask in range(1 << len(xy)):
            S = {xy[i] for i in range(len(xy)) if (mask >> i) & 1}
            cod = len(S); ok = True
            for c in zs:
                L = sum(1 for (a, b, cc) in E if cc == c and ('x', a) not in S and ('y', b) not in S)
                if L == 1: ok = False; break
                if L >= 2: cod += 1
            if ok: best = min(best, cod)
        v, C = vc(E)
        assert best == v, (E, best, v)
        # adjustment procedure, started from a minimum cover with as many z-vertices as possible
        allv = sorted({('x', a) for a, b, c in E} | {('y', b) for a, b, c in E} | {('z', c) for a, b, c in E}, key=repr)
        mins = [set(Cc) for Cc in itertools.combinations(allv, v)
                if all(('x', a) in Cc or ('y', b) in Cc or ('z', c) in Cc for a, b, c in E)]
        C = max(mins, key=lambda Cc: sum(1 for u in Cc if u[0] == 'z'))
        C = set(C); steps = 0
        while True:
            S = {u for u in C if u[0] != 'z'}
            single = None
            for c in zs:
                L = [(a, b) for (a, b, cc) in E if cc == c and ('x', a) not in S and ('y', b) not in S]
                if ('z', c) in C:
                    assert len(L) >= 1          # minimality
                    if len(L) == 1: single = (c, L[0])
                else:
                    assert len(L) == 0
            if single is None: break
            c, (a, b) = single
            C.remove(('z', c)); C.add(('x', a)); steps += 1
        n_adj += steps > 0
        S = {u for u in C if u[0] != 'z'}
        cod = len(S) + sum(1 for c in zs if sum(1 for (a, b, cc) in E if cc == c and ('x', a) not in S and ('y', b) not in S) >= 2)
        assert cod == v
        n_ok += 1
    print('T1 R107/R109: min piece codimension = VC(H) on', n_ok, 'random hypergraphs of the class; adjustment needed in', n_adj, 'of them and always ends at codimension VC')

def T2():
    cnt = 0
    while cnt < 60:
        E = rand_H()
        if not in_class(E): continue
        xs = sorted({a for a, b, c in E}, key=repr); ys = sorted({b for a, b, c in E}, key=repr)
        zs = sorted({c for a, b, c in E}, key=repr)
        N = len(xs) + len(ys)
        v, _ = vc(E)
        for p in (2, 3):
            if p ** N > 20000: continue
            z = 0
            for val in itertools.product(range(p), repeat=N):
                X = dict(zip(xs, val[:len(xs)])); Y = dict(zip(ys, val[len(xs):]))
                if all(sum(X[a] * Y[b] for (a, b, cc) in E if cc == c) % p == 0 for c in zs): z += 1
            assert z <= 2 ** N * p ** (N - v), (E, p, z, v)
            cnt += 1
    print('T2 R107: #Z(F_p) <= 2^N p^(N - VC) in', cnt, '(instance, p) pairs, coefficients 1, p = 2, 3')

def lp_half(n, edges):
    """half-integral optimum of the vertex cover LP via maximum matching / Koenig in the bipartite double cover."""
    adj = {i: [] for i in range(n)}
    for u, v in edges: adj[u].append(v); adj[v].append(u)
    matchR = {}; matchL = {}
    def aug(u, seen):
        for w in adj[u]:
            if w in seen: continue
            seen.add(w)
            if w not in matchR or aug(matchR[w], seen):
                matchR[w] = u; matchL[u] = w; return True
        return False
    for u in range(n): aug(u, set())
    # Koenig: Z = vertices reachable from unmatched left vertices by alternating paths
    ZL = {u for u in range(n) if u not in matchL}; ZR = set(); stack = list(ZL)
    while stack:
        u = stack.pop()
        for w in adj[u]:
            if w not in ZR:
                ZR.add(w)
                if w in matchR and matchR[w] not in ZL:
                    ZL.add(matchR[w]); stack.append(matchR[w])
    coverL = set(range(n)) - ZL; coverR = ZR
    val = {u: ((u in coverL) + (u in coverR)) / 2 for u in range(n)}
    return val

def vc_graph(n, edges, verts):
    verts = sorted(verts); E = [(u, v) for u, v in edges if u in verts and v in verts]
    for r in range(len(verts) + 1):
        for C in itertools.combinations(verts, r):
            Cs = set(C)
            if all(u in Cs or v in Cs for u, v in E): return r
def T3():
    both = 0; tot = 0
    for _ in range(250):
        n = random.randint(3, 10); col = [random.randrange(3) for _ in range(n)]
        edges = [(u, v) for u in range(n) for v in range(u + 1, n) if col[u] != col[v] and random.random() < .3]
        val = lp_half(n, edges)
        assert all(val[u] + val[v] >= 1 for u, v in edges)
        V1 = {u for u in val if val[u] == 1}; Vh = {u for u in val if val[u] == .5}
        a = vc_graph(n, edges, set(range(n))); b = vc_graph(n, edges, Vh)
        assert a == len(V1) + b, (a, len(V1), b)
        assert 2 * b >= len(Vh)
        tot += 1; both += bool(V1) and bool(Vh)
    print('T3 Nemhauser-Trotter: VC(G) = |V1| + VC(G[Vhalf]), VC(G[Vhalf]) >= |Vhalf|/2 on', tot, '3-coloured graphs (', both, 'with both parts nonempty)')

def T4():
    perms = list(itertools.permutations(range(3)))
    anti = all(not (all(a <= b for a, b in zip(s, t)) and s != t) for s in perms for t in perms)
    slices = [(i, a) for i in range(3) for a in range(3)]
    sc = min(r for r in range(7) for C in itertools.combinations(slices, r) if all(any(s[i] == a for i, a in C) for s in perms))
    res = []
    for p in (2, 3, 5):
        z = 0
        for x in itertools.product(range(p), repeat=3):
            for y in itertools.product(range(p), repeat=3):
                if (x[0]*y[1]-x[1]*y[0]) % p == 0 and (x[0]*y[2]-x[2]*y[0]) % p == 0 and (x[1]*y[2]-x[2]*y[1]) % p == 0: z += 1
        assert z == p**3 + (p**3 - 1) * p      # x = 0, or x != 0 and y in the line of x: dimension 4
        res.append((p, z))
    print('T4 F038: antichain:', anti, '; slice cover number:', sc, '; #{x cross y = 0}(F_p) = p^4 + p^3 - p:', res, '(dimension 4, GR = 2)')

if __name__ == '__main__':
    T1(); T2(); T3(); T4()
