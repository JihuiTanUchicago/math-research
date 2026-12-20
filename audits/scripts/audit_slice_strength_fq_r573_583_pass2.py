#!/usr/bin/env python3
"""Second AI audit, run 319, pass 2 of proofs/SLICE_STRENGTH_FQ_CLAUDE.md lines 498 to 538 (rounds 573 to 579,
row 26c-21f) and lines 539 to 588 (rounds 580 to 583, row 26c-21g).  Standard library only.

New angle for R107 / R109 (pass 1 tested emptiness of pieces and the combinatorial minimum only):
 PA  the piece analysis of round 575 gives an EXACT point count.  For an exact zero set S of the x- and
     y-coordinates and a z-vertex c with k surviving edges that have a private x- or y-coordinate and m <= 1
     surviving edge without one, the number of points of the piece over F_q is
        (q-1)^free * prod_c (q-1)^extra_c * (A_k if m = 0 else B_k),
     A_k = ((q-1)^k + (-1)^k (q-1)) / q   (k units with sum 0),   B_k = ((q-1)^k - (-1)^k) / q   (sum a fixed unit).
     PA compares the sum over all S with |Z(F_q)| counted from the definition (sum over x of q^(ny - rank M_x)),
     q = 2, 3, 5, 7, random nonzero coefficients, on random members of the matching class and of class W; and
     compares the degree of the count polynomial (evaluated at q = 10^9 + 7) with N - VC(H).
 PB  F038 and round 579 counts from the definition at p = 2, 3, 5, 7 (pass 1: p = 3, 5, 7 and p = 3, 5).
New angle for rounds 580 to 583:
 PC  h*(G) depends on the proper 3-colouring used to build T_G, not on G alone: path with 4 edges and C_6, cyclic
     colouring against the 2-colouring (exact hand values; the script evaluates the marginal entropies).
 PD  R112 with A = triangle tensor (not the path tensor of r582_pad): sc((A (+) <m>)^(x)2) = m^2 + 2 m VC + sc(A^2)
     by an exact minimum cover; product lemma of round 583 on pairs with both colourings.
"""
import itertools, random, math
random.seed(319)

# ---------- PA ----------
def gen(kind):
    nb = [random.randint(1, 2) for _ in range(3)]
    base = [[(g, i) for i in range(nb[g])] for g in range(3)]
    cnt = [0]
    def priv(g):
        cnt[0] += 1; return (g, 'p%d' % cnt[0])
    E = set()
    if kind == 'M':
        k = random.randint(0, min(nb))
        pm = [random.sample(base[g], k) for g in range(3)]
        for i in range(k): E.add((pm[0][i], pm[1][i], pm[2][i]))
    else:
        for c in base[2]:
            if random.random() < 0.7: E.add((random.choice(base[0]), random.choice(base[1]), c))
    for _ in range(random.randint(1, 4)):
        e = [random.choice(base[g]) for g in range(3)]
        r = random.random()
        if kind == 'W':
            gs = [random.choice([0, 1])] if r < 0.75 else [0, 1]
            if random.random() < 0.15: gs = gs + [2]
        else:
            gs = [random.randrange(3)] if r < 0.7 else random.sample(range(3), 2) if r < 0.9 else [0, 1, 2]
        for g in gs: e[g] = priv(g)
        E.add(tuple(e))
    return sorted(E, key=str)

def degs(E):
    d = {}
    for e in E:
        for v in e: d[v] = d.get(v, 0) + 1
    return d

def in_matching_class(E):
    d = degs(E)
    M = [e for e in E if all(d[v] > 1 for v in e)]
    return all(len(set(e[g] for e in M)) == len(M) for g in range(3))

def in_W(E):
    d = degs(E)
    for c in set(e[2] for e in E):
        if d[c] == 1: continue
        if sum(1 for e in E if e[2] == c and d[e[0]] > 1 and d[e[1]] > 1) > 1: return False
    return True

def vc(E):
    V = sorted(set(v for e in E for v in e), key=str)
    for k in range(len(V) + 1):
        for C in itertools.combinations(V, k):
            Cs = set(C)
            if all(any(v in Cs for v in e) for e in E): return k

def predicted(E, q):
    d = degs(E)
    X = sorted(set(e[0] for e in E), key=str); Y = sorted(set(e[1] for e in E), key=str)
    XY = X + Y
    Zs = sorted(set(e[2] for e in E), key=str)
    A = lambda k: ((q - 1) ** k + (-1) ** k * (q - 1)) // q
    B = lambda k: ((q - 1) ** k - (-1) ** k) // q
    total = 0
    for mask in range(1 << len(XY)):
        S = set(XY[i] for i in range(len(XY)) if mask >> i & 1)
        surv = [e for e in E if e[0] not in S and e[1] not in S]
        sv = set(v for e in surv for v in e[:2])
        # free units: coordinates outside S that are non-private, or private with a dead edge
        free = sum(1 for v in XY if v not in S and not (d[v] == 1 and v in sv))
        cnt = (q - 1) ** free
        for c in Zs:
            k = m = extra = 0
            for e in surv:
                if e[2] != c: continue
                p = (d[e[0]] == 1) + (d[e[1]] == 1)
                if p: k += 1; extra += p - 1
                else: m += 1
            assert m <= 1
            cnt *= (q - 1) ** extra * (A(k) if m == 0 else B(k))
            if cnt == 0: break
        total += cnt
    return total

def rank_mod(rows, p):
    rows = [r[:] for r in rows]; rk = 0
    ncol = len(rows[0]) if rows else 0
    for col in range(ncol):
        piv = next((i for i in range(rk, len(rows)) if rows[i][col] % p), None)
        if piv is None: continue
        rows[rk], rows[piv] = rows[piv], rows[rk]
        inv = pow(rows[rk][col], p - 2, p)
        rows[rk] = [a * inv % p for a in rows[rk]]
        for i in range(len(rows)):
            if i != rk and rows[i][col] % p:
                f = rows[i][col]
                rows[i] = [(a - f * b) % p for a, b in zip(rows[i], rows[rk])]
        rk += 1
    return rk

def brute(cells, dims, p):
    """cells: dict (i, j, k) -> coefficient.  |{(x, y) : T(x, y, .) = 0}| over F_p."""
    nx, ny, nz = dims
    tot = 0
    for x in itertools.product(range(p), repeat=nx):
        Mx = [[0] * ny for _ in range(nz)]
        for (i, j, k), c in cells.items():
            Mx[k][j] = (Mx[k][j] + c * x[i]) % p
        tot += p ** (ny - rank_mod(Mx, p))
    return tot

def test_PA():
    done = {'M': 0, 'W': 0}; seen = set(); pts = 0
    shapes = {'dbl': 0, 'full': 0, 'k3': 0}
    while min(done.values()) < 60:
        kind = 'M' if done['M'] <= done['W'] else 'W'
        E = gen(kind)
        if kind == 'M' and not in_matching_class(E): continue
        if kind == 'W' and not in_W(E): continue
        key = (kind, tuple(E))
        if key in seen: continue
        X = sorted(set(e[0] for e in E), key=str); Y = sorted(set(e[1] for e in E), key=str)
        Zs = sorted(set(e[2] for e in E), key=str)
        if len(X) > 5 or len(X) + len(Y) > 10: continue
        seen.add(key)
        d = degs(E)
        if any(d[e[0]] == 1 and d[e[1]] == 1 for e in E): shapes['dbl'] += 1
        if any(all(d[v] == 1 for v in e) for e in E): shapes['full'] += 1
        if max(sum(1 for e in E if e[2] == c) for c in Zs) >= 3: shapes['k3'] += 1
        N = len(X) + len(Y)
        for p in (2, 3, 5, 7):
            if p ** len(X) > 20000: continue
            cells = {(X.index(e[0]), Y.index(e[1]), Zs.index(e[2])): random.randrange(1, p) for e in E}
            b = brute(cells, (len(X), len(Y), len(Zs)), p)
            assert b == predicted(E, p), (kind, E, p, b, predicted(E, p))
            pts += 1
        big = 10 ** 9 + 7
        deg = round(math.log(predicted(E, big)) / math.log(big))
        assert deg == N - vc(E), (kind, E, deg, N, vc(E))
        done[kind] += 1
    print("PA  exact count of Z(F_q) = sum over exact zero sets of the piece counts: %d matching-class and %d class-W "
          "instances, %d (instance, q) pairs with q in {2,3,5,7}, all equal; degree of the count polynomial = N - VC(H) "
          "in all %d" % (done['M'], done['W'], pts, done['M'] + done['W']))
    print("    instances with an edge private in x and y: %d; fully private edge: %d; a z-vertex of degree >= 3: %d"
          % (shapes['dbl'], shapes['full'], shapes['k3']))

# ---------- PB ----------
def test_PB():
    sgn = {(0, 1, 2): 1, (1, 2, 0): 1, (2, 0, 1): 1, (0, 2, 1): -1, (2, 1, 0): -1, (1, 0, 2): -1}
    plane = {(a, b, c): 1 for a in range(3) for b in range(3) for c in range(3) if a + b + c == 2}
    assert len(plane) == 6
    for p in (2, 3, 5, 7):
        assert brute({k: v % p for k, v in sgn.items()}, (3, 3, 3), p) == p ** 4 + p ** 3 - p
        assert brute(plane, (3, 3, 3), p) == 4 * p ** 3 - 3 * p ** 2
    # slice cover of the plane support is 3
    V = [(g, i) for g in range(3) for i in range(3)]
    best = min(k for k in range(4) for C in itertools.combinations(V, k)
               if all(any((g, e[g]) in C for g in range(3)) for e in plane))
    assert best == 3
    print("PB  F038: |Z(F_p)| = p^4 + p^3 - p; plane a+b+c = 2: |Z(F_p)| = 4p^3 - 3p^2, slice cover 3: ok for p = 2, 3, 5, 7")

# ---------- PC, PD ----------
def graph_tensor(edges, col):
    """edges: pairs of vertices; col: vertex -> part in {0,1,2}.  One cell per edge, private index in the third part."""
    cells = []
    for n, (u, v) in enumerate(edges):
        assert col[u] != col[v]
        c = [None] * 3
        c[col[u]] = u; c[col[v]] = v
        c[3 - col[u] - col[v]] = ('p', n)
        cells.append(tuple(c))
    return cells

def H(ws):
    return -sum(w * math.log2(w) for w in ws if w > 0)

def marg_entropies(cells, P):
    out = []
    for g in range(3):
        m = {}
        for e, w in zip(cells, P): m[e[g]] = m.get(e[g], 0) + w
        out.append(H(m.values()))
    return out

def min_cover(cells):
    """exact minimum number of slices covering a set of cells (branch and bound, disjoint-cell lower bound)."""
    cells = list(cells)
    best = [len(cells)]
    def lb(rem):
        used = [set(), set(), set()]; n = 0
        for e in rem:
            if all(e[g] not in used[g] for g in range(3)):
                n += 1
                for g in range(3): used[g].add(e[g])
        return n
    def rec(rem, k):
        if not rem:
            best[0] = min(best[0], k); return
        if k + lb(rem) >= best[0]: return
        # branch on the cell whose slices cover most
        cnt = {}
        for e in rem:
            for g in range(3): cnt[(g, e[g])] = cnt.get((g, e[g]), 0) + 1
        e = max(rem, key=lambda e: max(cnt[(g, e[g])] for g in range(3)))
        for g in sorted(range(3), key=lambda g: -cnt[(g, e[g])]):
            rec([f for f in rem if f[g] != e[g]], k + 1)
    rec(cells, 0)
    return best[0]

def prod(c1, c2):
    return [tuple((a[g], b[g]) for g in range(3)) for a in c1 for b in c2]

def dsum_unit(c, m):
    return list(c) + [(('u', i),) * 3 for i in range(m)]

def nu(edges):
    best = 0
    for k in range(len(edges), 0, -1):
        for Msub in itertools.combinations(edges, k):
            vs = [v for e in Msub for v in e]
            if len(vs) == len(set(vs)): return k
    return best

def vcg(edges):
    V = sorted(set(v for e in edges for v in e))
    for k in range(len(V) + 1):
        for C in itertools.combinations(V, k):
            if all(u in C or v in C for u, v in edges): return k

def test_PC_PD():
    path4 = [(0, 1), (1, 2), (2, 3), (3, 4)]
    cyc = {i: i % 3 for i in range(12)}
    bip = {i: i % 2 for i in range(12)}
    Tc = graph_tensor(path4, cyc); Tb = graph_tensor(path4, bip)
    hc = marg_entropies(Tc, [0.25] * 4); hb = marg_entropies(Tb, [0.25] * 4)
    assert all(abs(h - 1.5) < 1e-12 for h in hc)
    # 2-colouring: the part of {v1, v3} has two used indices, so min_i H(P_i) <= 1 for every P; uniform P attains 1
    assert sorted(len(set(e[g] for e in Tb)) for g in range(3)) == [2, 3, 4] and abs(min(hb) - 1.0) < 1e-12
    c6 = [(i, (i + 1) % 6) for i in range(6)]
    C6c = graph_tensor(c6, cyc); C6b = graph_tensor(c6, bip)
    assert abs(min(marg_entropies(C6c, [1 / 6] * 6)) - (1 + math.log2(3) - 2 / 3)) < 1e-12
    assert sorted(len(set(e[g] for e in C6b)) for g in range(3)) == [3, 3, 6]
    assert abs(min(marg_entropies(C6b, [1 / 6] * 6)) - math.log2(3)) < 1e-12
    print("PC  path with 4 edges: h* = 3/2 for the colouring (0,1,2,0,1) of round 580, h* = 1 for the 2-colouring "
          "(Q~ = 2.83 against 2); C_6: 2^h* = %.4f cyclic, exactly 3 for the 2-colouring" % 2 ** (1 + math.log2(3) - 2 / 3))
    print("    covers: sc(path4) = %d, %d;  sc(path4 squared) = %d (cyclic), %d (2-colouring);  sc(C6 squared) = %d, %d"
          % (min_cover(Tc), min_cover(Tb), min_cover(prod(Tc, Tc)), min_cover(prod(Tb, Tb)),
             min_cover(prod(C6c, C6c)), min_cover(prod(C6b, C6b))))
    # PD: R112 padding with the triangle tensor
    tri = [(0, 1), (1, 2), (0, 2)]
    A = graph_tensor(tri, cyc)
    sA, sA2 = min_cover(A), min_cover(prod(A, A))
    assert sA == vcg(tri) == 2
    out = []
    for m in (1, 2, 3):
        T = dsum_unit(A, m)
        val = min_cover(prod(T, T))
        assert val == m * m + 2 * m * sA + sA2, (m, val)
        out.append("m = %d: %d" % (m, val))
    print("PD  R112, A = triangle tensor (sc 2, sc of the square %d): sc((A + <m>)^2) = m^2 + 4m + %d: %s"
          % (sA2, sA2, "; ".join(out)))
    # product lemma, round 583, and N2 of run 165, on pairs with both colourings
    graphs = {'P3': [(0, 1), (1, 2), (2, 3)], 'P4': path4, 'P5': [(i, i + 1) for i in range(5)], 'C3': tri,
              'C5': [(i, (i + 1) % 5) for i in range(5)], 'C6': c6, 'K13': [(0, 1), (0, 3), (0, 5)]}
    col5 = {0: 0, 1: 1, 2: 0, 3: 1, 4: 2}
    tens = []
    for name, ed in graphs.items():
        cols = [('cyc', cyc)] if name != 'C5' else [('c5', col5)]
        if name in ('P3', 'P4', 'P5', 'C6', 'K13'): cols.append(('bip', bip))
        if name == 'C5': pass
        for cn, cl in cols:
            try: tens.append((name + '/' + cn, ed, graph_tensor(ed, cl)))
            except AssertionError: pass
    n = 0; eq = 0
    for (n1, e1, t1), (n2, e2, t2) in itertools.combinations_with_replacement(tens, 2):
        if len(t1) * len(t2) > 30: continue
        s = min_cover(prod(t1, t2))
        lo = max(vcg(e1) * nu(e2), vcg(e2) * nu(e1)); hi = min(vcg(e1) * len(e2), vcg(e2) * len(e1))
        assert lo <= s <= hi, (n1, n2, lo, s, hi)
        n += 1; eq += (s == lo)
    print("    product lemma: max(VC nu) <= sc(T_G x T_H) <= min(VC |E|) on %d pairs of coloured graph tensors "
          "(lower bound attained in %d)" % (n, eq))

if __name__ == '__main__':
    test_PA(); test_PB(); test_PC_PD()
