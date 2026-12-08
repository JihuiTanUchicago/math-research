#!/usr/bin/env python3
"""Second AI audit, run 121: Sections 402 to 405 of proofs/MILESTONE_B_FILTERS_CLAUDE.md
(R580 BIASED-SZ / KS-STAR, R581 CLIQUE-PACK / KS-GROW / ROW-ESCAPE, R582 JOIN-PATTERN, R583 MM-WITNESS).
Standard library only.  Run: python3 audits/scripts/audit_r1537_r1540_star.py
"""
import itertools, math, random
from fractions import Fraction
random.seed(1537)
P = math.exp(-2)

def prob_one(monos, m, biases):
    """exact P(f = 1), f = XOR of monomials (bitmasks) in m independent bits."""
    tot = 0.0
    for u in range(1 << m):
        v = 0
        for mo in monos:
            if u & mo == mo: v ^= 1
        if v:
            pr = 1.0
            for i in range(m):
                pr *= biases[i] if u >> i & 1 else 1 - biases[i]
            tot += pr
    return tot

def A1():
    worst = 9.0; n = 0
    for _ in range(4000):
        m = random.randint(1, 7); D = random.randint(0, min(m, 4))
        p = random.choice([P, 0.3, 0.5, 0.05])
        biases = [random.choice([p, 1 - p, random.uniform(p, 1 - p)]) for _ in range(m)]
        cand = [x for x in range(1 << m) if bin(x).count('1') <= D]
        monos = set(random.sample(cand, random.randint(1, min(len(cand), 6))))
        d = max(bin(x).count('1') for x in monos)
        pr = prob_one(monos, m, biases)
        worst = min(worst, pr / p ** d); n += 1
        assert pr >= p ** d * (1 - 1e-12), (monos, biases)
    # tightness: product of D variables of bias p
    assert abs(prob_one({0b111}, 3, [P] * 3) - P ** 3) < 1e-15
    print("A1 BIASED-SZ: %d random polynomials, min P(f=1)/p^D = %.4f (>= 1), tight on monomials" % (n, worst))

def images(edges, nv):
    """all distinct edge sets (frozensets of sorted pairs on range(nv)) isomorphic to the graph."""
    out = set()
    for perm in itertools.permutations(range(nv)):
        out.add(frozenset((min(perm[a], perm[b]), max(perm[a], perm[b])) for a, b in edges))
    return out

def all_graphs(nv):
    pairs = list(itertools.combinations(range(nv), 2))
    for mask in range(1 << len(pairs)):
        yield [pairs[i] for i in range(len(pairs)) if mask >> i & 1]

def A2():
    """404.3 Step 5: G_1 on vertices 0..g-1, u2 = vertex 0, F = G_1 - u2 on 1..g-1 (= U*), b = vertex 0.
    Coefficient of the b-monomial W0 = N(u2) in g(b) = sum over copies G' of G_1 on {b} cup U* with
    G' - b inside Gamma[U*] = F of prod_(u in N_G'(b)) Gamma_bu.  Claim: exactly one such copy."""
    cnt = 0; nonzero_other = 0
    for g in (2, 3, 4, 5):
        for E in all_graphs(g):
            for u2 in range(g):
                # relabel so that u2 = 0
                rel = lambda v: 0 if v == u2 else (u2 if v == 0 else v)
                E1 = [(min(rel(a), rel(b)), max(rel(a), rel(b))) for a, b in E]
                F = frozenset(e for e in E1 if 0 not in e)
                W0 = frozenset(e for e in E1 if 0 in e)
                coef = {}
                for im in images(E1, g):
                    rest = frozenset(e for e in im if 0 not in e)
                    if rest <= F:
                        W = frozenset(e for e in im if 0 in e)
                        coef[W] = coef.get(W, 0) ^ 1
                assert coef.get(W0, 0) == 1, (E1,)
                cnt += 1
    print("A2 JOIN-PATTERN Step 5: coefficient of the W0 monomial of g(b) is 1 in all %d cases (G_1 on 2..5 vertices, every u2)" % cnt)

def A3():
    """404.3 Step 2: copies of H = K_2 join G_1 on {x} cup L in which x has degree Delta correspond to copies of G_0 on L."""
    cnt = 0
    for g in (1, 2, 3, 4):
        for E in all_graphs(g):
            nv = g + 2            # vertices 0..g-1 = G_1, g = u1, g+1 = v
            H = list(E) + [(i, g) for i in range(g)] + [(i, g + 1) for i in range(g + 1)]
            G0 = list(E) + [(i, g) for i in range(g)]
            x = g + 1
            top = set()
            for im in images(H, nv):
                if sum(1 for e in im if x in e) == nv - 1:
                    top.add(frozenset(e for e in im if x not in e))
            assert top == images(G0, nv - 1), E
            assert len(top) == sum(1 for im in images(H, nv) if sum(1 for e in im if x in e) == nv - 1)
            cnt += 1
    print("A3 JOIN-PATTERN Step 2: top coefficient = number of copies of G_0, %d graphs G_1 on 1..4 vertices" % cnt)

def det2(rows):
    """determinant over F2 of a square 0/1 matrix given as list of lists."""
    M = [r[:] for r in rows]; n = len(M)
    for c in range(n):
        piv = next((r for r in range(c, n) if M[r][c]), None)
        if piv is None: return 0
        M[c], M[piv] = M[piv], M[c]
        for r in range(c + 1, n):
            if M[r][c]: M[r] = [a ^ b for a, b in zip(M[r], M[c])]
    return 1

def rank_vecs(vs):
    basis = []
    for v in vs:
        for b in basis: v = min(v, v ^ b)
        if v: basis.append(v)
    return len(basis)

def A4():
    """404.3 Steps 3 to 5 end to end on small instances: dim V_a >= T = #{b : g(b) = 1} whenever a block U*
    induces F and det[h(U*)] = 1.  Row a: M(a, b) = sum_U det[h(U)] #copies of G_0 on {a, b} cup U (mod 2)."""
    trials = 0; mind = 99; viol = 0; eq = 0
    for g, nB, nblocks, reps in ((3, 4, 2, 14), (4, 3, 2, 5)):
        f = g - 1                      # |F| = Delta - 2, Delta = g + 1
        graphs = [E for E in all_graphs(g)]
        for _ in range(reps * 4):
            E = random.choice(graphs)
            u2 = random.randrange(g)
            G0 = list(E) + [(i, g) for i in range(g)]        # on g + 1 vertices
            G1im = images(E, g)
            G0im = images(G0, g + 1)
            Fedges = [(a, b) for a, b in E if u2 not in (a, b)]
            Fverts = [v for v in range(g) if v != u2]
            # vertices: a = 0, B = 1..nB, C* = blocks
            Bv = list(range(1, nB + 1)); Cv = list(range(nB + 1, nB + 1 + f * nblocks))
            blocks = [Cv[i * f:(i + 1) * f] for i in range(nblocks)]
            Gam = set()
            for u, v in itertools.combinations(Bv + Cv, 2):
                if random.random() < 0.5: Gam.add((u, v))
            # force block 0 to induce F
            for u, v in itertools.combinations(blocks[0], 2): Gam.discard((u, v))
            mp = dict(zip(Fverts, blocks[0]))
            for a, b in Fedges: Gam.add((min(mp[a], mp[b]), max(mp[a], mp[b])))
            while True:
                h = [{u: random.randint(0, 1) for u in Cv} for _ in range(f)]
                if det2([[h[j][u] for j in range(f)] for u in blocks[0]]): break
            def copies(imgs, verts, edgeset):
                c = 0
                for im in imgs:
                    if all((min(verts[a], verts[b]), max(verts[a], verts[b])) in edgeset for a, b in im): c ^= 1
                return c
            T = sum(copies(G1im, [b] + blocks[0], Gam) for b in Bv)
            abits = Bv + Cv
            dets = {U: det2([[h[j][u] for j in range(f)] for u in U]) for U in itertools.combinations(Cv, f)}
            vals = set()
            for mask in range(1 << len(abits)):
                G2 = set(Gam)
                for i, u in enumerate(abits):
                    if mask >> i & 1: G2.add((0, u))
                row = 0
                for bi, b in enumerate(Bv):
                    e = 0
                    for U, d in dets.items():
                        if d: e ^= copies(G0im, [0, b] + list(U), G2)
                    row |= e << bi
                vals.add(row)
            d = rank_vecs(sorted(vals))
            trials += 1; mind = min(mind, d - T); viol += d < T; eq += d == T
    print("A4 JOIN-PATTERN span condition: %d instances (Delta = 4, 5), violations of dim V_a >= T: %d, min(dim - T) = %d, equality in %d" % (trials, viol, mind, eq))
    assert viol == 0

def A5():
    """403.1: exact Delta/mu^2 against the bound sum_i q0^i/i! and against q0^2."""
    worst = 0.0; worst2 = 0.0; rows = 0
    for m in (10**3, 10**4, 10**6, 10**9, 10**12):
        for eps in (0.05, 0.25, 0.5):
            jmax = int((1 - eps) * math.log(m) / 2)
            for j in range(3, jmax + 1):
                q0 = j * j * m ** (-(1 + eps) / 2)
                ex = 0.0
                for i in range(2, j):
                    # ln P(|J cap J1| = i) = ln C(j,i) C(m-j, j-i) / C(m, j)
                    lg = (math.lgamma(j + 1) - math.lgamma(i + 1) - math.lgamma(j - i + 1)
                          + math.lgamma(m - j + 1) - math.lgamma(j - i + 1) - math.lgamma(m - 2 * j + i + 1)
                          - (math.lgamma(m + 1) - math.lgamma(j + 1) - math.lgamma(m - j + 1)))
                    ex += math.exp(lg + 2 * i * (i - 1) / 2)       # p^(-C(i,2)) = e^(2 C(i,2))
                bd = sum(q0 ** i / math.factorial(i) for i in range(2, j))
                if ex > 0:
                    worst = max(worst, ex / bd); worst2 = max(worst2, ex / q0 ** 2)
                lmu = (math.lgamma(m + 1) - math.lgamma(j + 1) - math.lgamma(m - j + 1)) - 2 * j * (j - 1) / 2
                assert lmu > (1 + eps) * math.log(m), (m, j, eps)
                rows += 1
    assert worst <= 1 + 1e-9
    print("A5 CLIQUE-PACK: %d (m, eps, j): max exact(Delta/mu^2)/sum q0^i/i! = %.3f, max exact/q0^2 = %.3f; mu > m^(1+eps) always" % (rows, worst, worst2))
    # j = 1, 2 are outside the lemma (3 <= j); record what KS-GROW needs for s = 4, 5.
    # range of j in KS-GROW: s - 3 <= (1 - eps) ln n / 2.693 - 3 against (1 - eps') ln(p w / 2)/2 with w = n/7
    for n in (1e6, 1e12, 1e30, 1e100):
        for eps in (0.01, 0.3):
            j = (1 - eps) * math.log(n) / math.log(2 * math.e ** 2) - 3
            mm = P * (n / 7) / 2
            print("     n = %.0e eps = %.2f: j_max = %6.2f, log_(1/p)(p w / 2) = %6.2f, ratio %.3f" % (n, eps, j, math.log(mm) / 2, j / (math.log(mm) / 2)))

def A6():
    """403.3 ROW-ESCAPE exact: r rows, row i = polynomial map of degree <= D of 3 private bits into F2^c."""
    worst = 0.0; n = 0
    for _ in range(400):
        r = random.randint(2, 3); c = random.randint(2, 4); D = random.randint(1, 3); nb = 3
        p = random.choice([P, 0.3, 0.5])
        maps = []; dims = []
        for i in range(r):
            cand = [x for x in range(1 << nb) if bin(x).count('1') <= D]
            coords = [set(random.sample(cand, random.randint(0, 4))) for _ in range(c)]
            table = []
            for u in range(1 << nb):
                v = 0
                for ci, monos in enumerate(coords):
                    b = 0
                    for mo in monos:
                        if u & mo == mo: b ^= 1
                    v |= b << ci
                table.append(v)
            maps.append(table); dims.append(rank_vecs(sorted(set(table))))
        tmax = min(dims)
        dist = {}
        for us in itertools.product(range(1 << nb), repeat=r):
            pr = 1.0
            for u in us:
                for i in range(nb): pr *= p if u >> i & 1 else 1 - p
            rk = rank_vecs([maps[i][us[i]] for i in range(r)])
            dist[rk] = dist.get(rk, 0) + pr
        for t in range(1, tmax + 1):
            lhs = sum(v for k, v in dist.items() if k < t)
            q = p ** D
            rhs = sum(math.comb(r, i) * q ** i * (1 - q) ** (r - i) for i in range(0, min(t, r + 1)))
            assert lhs <= rhs + 1e-12, (lhs, rhs)
            worst = max(worst, lhs / rhs); n += 1
    print("A6 ROW-ESCAPE: %d exact cases, max P(rank < t)/P(Bin(r, p^D) < t) = %.4f" % (n, worst))

def A7():
    """405: STS witness for m = 6 and the block structure of M_h; triangle witness n = 9."""
    m = 6
    U = [[1, 2, 3], [4, 8, 12], [16, 32, 48]]
    X, Y, Z = U
    I1 = {x ^ y: (x, y) for x in X for y in Y}; I2 = {y ^ z: (y, z) for y in Y for z in Z}; I3 = {x ^ z: (x, z) for x in X for z in Z}
    assert len(I1) == len(I2) == len(I3) == 9 and not (set(I1) & set(I2)) and not (set(I1) & set(I3)) and not (set(I2) & set(I3))
    lines = set(frozenset((a, b, a ^ b)) for a in range(1, 64) for b in range(1, 64) if a != b)
    mixed = [(e, f, g) for e in I1 for f in I2 for g in I3 if frozenset((e, f, g)) in lines and len({e, f, g}) == 3]
    assert len(mixed) == 27 and all(I1[e][0] == I3[g][0] and I1[e][1] == I2[f][0] and I2[f][1] == I3[g][1] for e, f, g in mixed)
    # block structure: quadratic part of D_h P on I1 x I2 for h supported on I3
    for _ in range(50):
        h = {g: random.randint(0, 1) for g in I3}
        for e in I1:
            for f in I2:
                ent = 0
                for g in I3:
                    if h[g] and frozenset((e, f, g)) in lines: ent ^= 1
                x, y = I1[e]; y1, z = I2[f]
                assert ent == (h[x ^ z] if y == y1 else 0)
    # triangle witness, n = 9, parts of size 3
    parts = [[0, 1, 2], [3, 4, 5], [6, 7, 8]]
    def kind(e):
        a, b = sorted(e); return (a // 3, b // 3)
    tri = [t for t in itertools.combinations(range(9), 3)
           if sorted(kind(e) for e in itertools.combinations(t, 2)) == [(0, 1), (0, 2), (1, 2)]]
    assert len(tri) == 27
    # non-clean monomials inside the union of the images (two coordinates in one image) exist for STS:
    two = [l for l in lines if sum(1 for q in l if q in I1) >= 2 and all(q in I1 or q in I2 or q in I3 for q in l)]
    print("A7 MM-WITNESS: STS m = 6 witness w = 3 clean (27 mixed lines = the MM triples), block entry = h_(x+z)[y = y1] in 50 samples; "
          "triangle n = 9: 27 mixed triangles; STS lines inside the images with two points in the row image: %d" % len(two))

def A8():
    for s in (4, 5, 6, 8):
        cs = math.log(2) * P ** (s - 2) / (3 * 2 ** (s - 1))
        print("A8 s = %d: c_s = ln2 p^(s-2)/(3 2^(s-1)) = %.3e; 3 c_s = %.3e; (p/2)^(s-2) = %.3e" % (s, cs, 3 * cs, (P / 2) ** (s - 2)))
    print("   prod (1 - 2^-i) = %.5f; ln(2 e^2) = %.4f; 2 ln(2e^2)^2 = %.3f; crossing ln n = %.2f, n = %.2e"
          % (math.prod(1 - 2.0 ** -i for i in range(1, 60)), math.log(2 * math.e ** 2), 2 * math.log(2 * math.e ** 2) ** 2,
             2 / math.log(2) * 2 * math.log(2 * math.e ** 2) ** 2, math.exp(2 / math.log(2) * 2 * math.log(2 * math.e ** 2) ** 2)))
    print("   (3 p^2/16) ln(1/(1-p)) = %.6f" % (3 * P * P / 16 * math.log(1 / (1 - P))))

if __name__ == "__main__":
    A1(); A2(); A3(); A5(); A6(); A7(); A8(); A4()
