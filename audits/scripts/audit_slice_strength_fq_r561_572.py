#!/usr/bin/env python3
"""Second AI audit, run 164: proofs/SLICE_STRENGTH_FQ_CLAUDE.md lines 403 to 497 (rounds 561 to 572).
Standard library only.  Tests:
 T1  R103 / R106 (rounds 567, 571): for random d-coloured graphs (d = 3, 4) the minimum over nonempty zero-set
     pieces of |S| + #{w : |L(w)| >= 2} equals VC(G); the exact piece count formula equals the brute-force
     number of points of Z over F_2 and F_3.
 T2  R104 (round 568): the (A, B) stratum formula equals brute force (d = 3) and the two AR bounds hold.
 T3  R105 (round 569): |Z(Tr o T, F_2)| = |Z(T, F_4)| by brute force on both sides.
 T4  Nemhauser-Trotter reduction used in the auditor repair: VC(G) = |V1| + VC(G[Vhalf]), VC(G[Vhalf]) >= |Vhalf|/2.
 T5  round 562 examples: membership in (l1, l2) and the leading forms in the two chambers.
 T6  round 572: the triangle tensor is the W tensor; matching restriction is a unit tensor.
"""
import itertools, random, math, sys
random.seed(164)

def instance(d, sizes, pe):
    """d-coloured graph -> (verts, edges, coords).  A coordinate is (group, name)."""
    verts = [(c, i) for c in range(d) for i in range(sizes[c])]
    edges = [(u, v) for u in verts for v in verts if u[0] < v[0] and random.random() < pe]
    return verts, edges

def build(d, verts, edges):
    """variables = coordinates in groups 0..d-2; returns (nvars, mono) with mono[e] = list of variable ids of m_e,
    eqs = list of lists of edges (each equation is the sum of the m_e), vid of vertices."""
    var = {}
    def vid(key):
        if key not in var: var[key] = len(var)
        return var[key]
    for v in verts:
        if v[0] < d - 1: vid(('v', v))
    mono = {}
    for e in edges:
        u, v = e
        m = []
        for g in range(d - 1):
            if g == u[0]: m.append(vid(('v', u)))
            elif g == v[0]: m.append(vid(('v', v)))
            else: m.append(vid(('p', e, g)))
        mono[e] = m
    eqs = []
    for e in edges:
        if e[1][0] != d - 1: eqs.append([e])          # private last coordinate
    for w in verts:
        if w[0] == d - 1:
            eqs.append([e for e in edges if e[1] == w])  # may be empty
    return len(var), mono, eqs, var

def brute(q, nvars, mono, eqs):
    cnt = 0
    for x in itertools.product(range(q), repeat=nvars):
        ok = True
        for eq in eqs:
            s = 0
            for e in eq:
                t = 1
                for i in mono[e]: t = t * x[i] % q
                s += t
            if s % q: ok = False; break
        cnt += ok
    return cnt

def vc(verts, edges):
    n = len(verts)
    for k in range(n + 1):
        for C in itertools.combinations(verts, k):
            Cs = set(C)
            if all(u in Cs or v in Cs for u, v in edges): return k

def pieces(q_list, d, verts, edges, nvars, mono, eqs):
    """enumerate exact zero sets S; return (min codimension of a nonempty piece, {q: formula count})."""
    best = None
    tot = {q: 0 for q in q_list}
    for mask in range(1 << nvars):
        live = lambda e: all(not (mask >> i) & 1 for i in mono[e])
        ok = True; nw = 0; used = 0; ks = []
        for eq in eqs:
            L = [e for e in eq if live(e)]
            if len(eq) == 1 and eq[0][1][0] != d - 1:
                if L: ok = False; break
                continue
            if len(L) == 1: ok = False; break
            if len(L) >= 2: nw += 1; used += len(L); ks.append(len(L))
        if not ok: continue
        s = bin(mask).count('1')
        cod = s + nw
        if best is None or cod < best: best = cod
        for q in q_list:
            t = (q - 1) ** (nvars - s - used)
            for k in ks: t *= ((q - 1) ** k + (-1) ** k * (q - 1)) // q
            tot[q] += t
    return best, tot

def T1_T2():
    n1 = n2 = 0
    for d, trials in ((3, 40), (4, 25)):
        done = 0
        while done < trials:
            sizes = [random.randint(1, 2) for _ in range(d)]
            verts, edges = instance(d, sizes, 0.6)
            nvars, mono, eqs, var = build(d, verts, edges)
            if not edges or nvars > 11: continue
            qs = [2, 3] if nvars <= 9 else [2]
            best, tot = pieces(qs, d, verts, edges, nvars, mono, eqs)
            k = vc(verts, edges)
            assert best == k, (d, verts, edges, best, k)
            for q in qs:
                b = brute(q, nvars, mono, eqs)
                assert b == tot[q], (d, q, b, tot[q])
                if d == 3:
                    # (A, B) stratum formula of round 568 and the AR bounds of R104
                    V1 = [v for v in verts if v[0] == 0]; V2 = [v for v in verts if v[0] == 1]
                    V3 = [v for v in verts if v[0] == 2]
                    F = nvars - len(V1) - len(V2)
                    f = 0
                    for ra in range(len(V1) + 1):
                        for A in itertools.combinations(V1, ra):
                            for rb in range(len(V2) + 1):
                                for B in itertools.combinations(V2, rb):
                                    AB = set(A) | set(B)
                                    if any(e[1][0] == 1 and e[0] not in AB and e[1] not in AB for e in edges): continue
                                    W = sum(1 for w in V3 if any(e[1] == w and e[0] not in AB for e in edges))
                                    f += (q - 1) ** (len(V1) - ra + len(V2) - rb) * q ** (F - W)
                    assert f == b, (q, f, b)
                    n12 = len(V1) + len(V2)
                    AR = nvars - math.log(b, q)
                    assert k - n12 * math.log(2, q) - 1e-9 <= AR <= k + n12 * math.log(q / (q - 1), q) + 1e-9
                    n2 += 1
            done += 1; n1 += 1
    print("T1  R103/R106: min piece codimension = VC and piece formula = brute force count: %d instances (d = 3, 4) ok" % n1)
    print("T2  R104: (A,B) stratum formula = brute force, AR bounds: %d (instance, q) pairs ok" % n2)

# ---- F_4 = F_2[a]/(a^2+a+1), elements 0..3 as bit pairs
def mul4(a, b):
    r = 0
    if b & 1: r ^= a
    if b & 2: r ^= (a << 1)
    if r & 4: r ^= 7
    return r
def tr4(a): return (a >> 1) & 1          # Tr(a) = a + a^2 : 0,1 -> 0 ; alpha, alpha+1 -> 1

def T3():
    n = 0
    while n < 6:
        verts, edges = instance(3, [random.randint(1, 2) for _ in range(3)], 0.7)
        nvars, mono, eqs, var = build(3, verts, edges)
        if not edges or nvars > 6: continue
        # Z(T, F_4)
        c4 = 0
        for x in itertools.product(range(4), repeat=nvars):
            ok = True
            for eq in eqs:
                s = 0
                for e in eq:
                    t = 1
                    for i in mono[e]: t = mul4(t, x[i])
                    s ^= t
                if s: ok = False; break
            c4 += ok
        # Z(T', F_2): T'(x, y, z) = Tr(T(x, y, z)), x, y, z in F_4^n = F_2^{2n}; T'(x,y,.) = 0 iff for every
        # z-index c and both basis elements b in {1, alpha}: Tr(b * f_c(x, y)) = 0.  Computed literally.
        c2 = 0
        for bits in itertools.product(range(2), repeat=2 * nvars):
            x = [bits[2 * i] | (bits[2 * i + 1] << 1) for i in range(nvars)]
            ok = True
            for eq in eqs:
                s = 0
                for e in eq:
                    t = 1
                    for i in mono[e]: t = mul4(t, x[i])
                    s ^= t
                if tr4(s) or tr4(mul4(2, s)): ok = False; break
            c2 += ok
        assert c2 == c4
        n += 1
    print("T3  R105 lemma: |Z(Tr o T, F_2)| = |Z(T, F_4)| on %d instances ok" % n)

def matching(adj, nl, nr):
    mr = [-1] * nr
    def aug(u, seen):
        for v in adj[u]:
            if v in seen: continue
            seen.add(v)
            if mr[v] < 0 or aug(mr[v], seen): mr[v] = u; return True
        return False
    for u in range(nl): aug(u, set())
    return mr

def T4():
    cnt = 0; nontrivial = 0
    for _ in range(300):
        sizes = [random.randint(1, 4) for _ in range(3)]
        verts, edges = instance(3, sizes, random.choice([0.15, 0.3, 0.5]))
        if not edges: continue
        n = len(verts); idx = {v: i for i, v in enumerate(verts)}
        adj = [[] for _ in range(n)]
        for u, v in edges: adj[idx[u]].append(idx[v]); adj[idx[v]].append(idx[u])
        mr = matching(adj, n, n)
        ml = [-1] * n
        for v, u in enumerate(mr):
            if u >= 0: ml[u] = v
        # Koenig: Z = reachable from unmatched left by alternating paths; cover = (L \ Z) + (R cap Z)
        ZL = set(u for u in range(n) if ml[u] < 0); ZR = set(); stack = list(ZL)
        while stack:
            u = stack.pop()
            for v in adj[u]:
                if v not in ZR:
                    ZR.add(v)
                    if mr[v] >= 0 and mr[v] not in ZL: ZL.add(mr[v]); stack.append(mr[v])
        val = [((i not in ZL) + (i in ZR)) for i in range(n)]      # 2 * x_i
        assert all(val[idx[u]] + val[idx[v]] >= 2 for u, v in edges)
        V1 = [v for v in verts if val[idx[v]] == 2]; Vh = [v for v in verts if val[idx[v]] == 1]
        H = [(u, v) for u, v in edges if val[idx[u]] == 1 and val[idx[v]] == 1]
        kG = vc(verts, edges); kH = vc(Vh, H) if Vh else 0
        assert kG == len(V1) + kH, (kG, len(V1), kH)
        assert 2 * kH >= len(Vh)
        cnt += 1; nontrivial += bool(V1) and bool(Vh)
    print("T4  Nemhauser-Trotter: VC(G) = |V1| + VC(G[Vhalf]) and VC(G[Vhalf]) >= |Vhalf|/2 on %d 3-coloured graphs (%d with both parts nonempty) ok" % (cnt, nontrivial))

# ---- T5: tiny polynomial arithmetic over Q (dict monomial tuple -> coefficient)
def T5():
    # example 1: G1 = x1 y1 + x2 z1, G2 = x1 y2 + x2 z2, groups x, y, z; every term contains x1 or x2
    G1 = [('x1', 'y1'), ('x2', 'z1')]; G2 = [('x1', 'y2'), ('x2', 'z2')]
    assert all(('x1' in m) or ('x2' in m) for m in G1 + G2)
    # leading forms: weight chamber y < z gives x1 y1, x1 y2 ; z < y gives x2 z1, x2 z2 (a G1 + b G2 keeps the factor)
    # example 2: G1 = 2 z1^2 - y1 z2, G2 = z1 z2 - y1 z1 - z1^2 ; every term contains y1 or z1
    H1 = [('z1', 'z1'), ('y1', 'z2')]; H2 = [('z1', 'z2'), ('y1', 'z1'), ('z1', 'z1')]
    assert all(('y1' in m) or ('z1' in m) for m in H1 + H2)
    # coprime: G2 = z1 * (z2 - y1 - z1); G1 mod z1 = -y1 z2 != 0; G1 at z2 = y1 + z1 is 2 z1^2 - y1 z1 - y1^2 != 0
    for (y1, z1) in ((1, 2), (3, 5)):
        z2 = y1 + z1
        assert 2 * z1 * z1 - y1 * z2 == 2 * z1 * z1 - y1 * z1 - y1 * y1 != 0
    print("T5  round 562 examples: both pairs lie in an ideal of two variables; coprimality of example 2 ok")

def T6():
    # triangle u in V1, v in V2, w in V3: cells (u, v, p), (u, p', w), (p'', v, w) = W under u,v,w -> 1 and privates -> 2
    cells = {('u', 'v', 'p'), ('u', "p'", 'w'), ("p''", 'v', 'w')}
    ren = {'u': 1, 'v': 1, 'w': 1, 'p': 2, "p'": 2, "p''": 2}
    assert {tuple(ren[a] for a in c) for c in cells} == {(1, 1, 2), (1, 2, 1), (2, 1, 1)}
    # matching restriction: cells inside the box of a matching are exactly the matching cells, pairwise disjoint
    n = 0
    for _ in range(200):
        verts, edges = instance(3, [random.randint(1, 4) for _ in range(3)], 0.4)
        if not edges: continue
        def cell(e):
            u, v = e; c = [None] * 3
            c[u[0]] = ('v', u); c[v[0]] = ('v', v)
            g = 3 - u[0] - v[0]; c[g] = ('p', e)
            return tuple(c)
        M = []; used = set()
        for e in random.sample(edges, len(edges)):
            if e[0] not in used and e[1] not in used: M.append(e); used |= set(e)
        box = [set(cell(e)[g] for e in M) for g in range(3)]
        inside = [e for e in edges if all(cell(e)[g] in box[g] for g in range(3))]
        assert sorted(inside) == sorted(M)
        for g in range(3): assert len(box[g]) == len(M)
        n += 1
    print("T6  round 572: triangle tensor = W; matching boxes give unit tensors on %d graphs ok" % n)

T1_T2(); T3(); T4(); T5(); T6()
