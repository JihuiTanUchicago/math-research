#!/usr/bin/env python3
"""Second AI audit of proofs/TERM_RANK_F2_CLAUDE.md (R224-R227). Standard library only.
Modes: lemmaA | cube | q1 | cb | orbit | r220 | all
 lemmaA: every maximal intersecting family in X1 x X2 x X3 (several box formats) lies in a star,
         a majority family M(p) or an even cube.
 cube  : full even cube with coefficients (al,be,ga,de): Q = 2 iff char != 2 and product is a
         nonzero square; exhaustive over F2, F3, F4, F5 by brute force on GL2 x GL2.
 q1    : every intersecting support in [3]^3 over F2 has Q <= 1 (exhaustive brute force, no SAT).
 cb    : char-2 Cauchy-Binet for P_d (d = 3, 4) on random rectangular instances over F2 and F4;
         F3 control (identity must fail there).
 r220  : R220 at r = 3, s = 1 over F2, exhaustive (<3> + slice-rank-one has Q >= 2).
 orbit : every tensor (A x B x C)<3>, A,B,C in GL3(F2) (all 168^3 triples) has P = 1.
"""
import sys, itertools, random
from itertools import permutations, product, combinations

# ---------- fields ----------
class Fp:
    def __init__(s, p): s.p = p; s.els = list(range(p)); s.char = p
    def add(s, a, b): return (a + b) % s.p
    def mul(s, a, b): return (a * b) % s.p
class F4:
    char = 2; els = [0, 1, 2, 3]
    def add(s, a, b): return a ^ b
    def mul(s, a, b):
        r = 0
        for i in range(2):
            if (b >> i) & 1: r ^= a << i
        if r & 4: r ^= 7
        return r

# ---------- Lemma A ----------
def share(u, v): return any(a == b for a, b in zip(u, v))
def maximal_cliques(cells):
    adj = {u: {v for v in cells if v != u and share(u, v)} for u in cells}
    out = []
    def bk(R, P, X):
        if not P and not X: out.append(frozenset(R)); return
        piv = max(P | X, key=lambda u: len(adj[u] & P))
        for v in list(P - adj[piv]):
            bk(R | {v}, P & adj[v], X & adj[v]); P = P - {v}; X = X | {v}
    bk(set(), set(cells), set())
    return out
def classify(Z, dims):
    Z = set(Z)
    for f in range(3):
        if len({c[f] for c in Z}) <= 1: return 'star'
    for p in product(*[range(n) for n in dims]):
        if all(sum(a == b for a, b in zip(c, p)) >= 2 for c in Z): return 'majority'
    vals = [sorted({c[f] for c in Z}) for f in range(3)]
    if all(len(v) == 2 for v in vals):
        (a, d), (b, b2), (c, c2) = vals
        for E in ({(a, b, c), (a, b2, c2), (d, b, c2), (d, b2, c)}, {(a, b, c2), (a, b2, c), (d, b, c), (d, b2, c2)}):
            if Z <= E: return 'cube'
    return None
def mode_lemmaA():
    for dims in [(2, 2, 2), (2, 2, 3), (2, 3, 3), (3, 3, 3), (2, 3, 4), (3, 3, 4), (2, 2, 5), (4, 4, 4), (3, 4, 5), (5, 5, 5)]:
        cells = list(product(*[range(n) for n in dims]))
        mc = maximal_cliques(cells)
        cnt = {}
        for Z in mc:
            k = classify(Z, dims)
            assert k is not None, (dims, sorted(Z))
            cnt[k] = cnt.get(k, 0) + 1
        print('lemmaA', dims, 'maximal families', len(mc), cnt)
    # all (not only maximal) intersecting families in [2]^3 and [3]^3 by random greedy growth
    random.seed(1)
    for dims in [(3, 3, 3), (4, 4, 4), (6, 6, 6)]:
        cells = list(product(*[range(n) for n in dims]))
        for _ in range(3000):
            Z = []
            for c in random.sample(cells, len(cells)):
                if all(share(c, z) for z in Z) and random.random() < 0.7: Z.append(c)
            assert classify(Z, dims) is not None, Z
        print('lemmaA random intersecting families', dims, 'ok')

# ---------- 2x2x2 even cube ----------
def gl2(F):
    out = []
    for a, b, c, d in product(F.els, repeat=4):
        if F.add(F.mul(a, d), F.mul((F.char - 1) if F.char > 2 else 1, F.mul(b, c))) != 0: out.append((a, b, c, d))
    return out
def q2_222(F, T, G):
    """T dict (i,j,k)->coef, 2x2x2. Q = 2 iff some A, B in GL2 make rows (0,1),(1,0) of the
    4 x 2 flattening zero and rows (0,0),(1,1) independent (then C exists)."""
    neg1 = (F.char - 1) if F.char > 2 else 1
    for A in G:
        # U[i][j][k] = sum_a A[i][a] T[a][j][k]
        U = [[[F.add(F.mul(A[2 * i], T[0][j][k]), F.mul(A[2 * i + 1], T[1][j][k])) for k in range(2)] for j in range(2)] for i in range(2)]
        for B in G:
            def row(i, j): return tuple(F.add(F.mul(B[2 * j], U[i][0][k]), F.mul(B[2 * j + 1], U[i][1][k])) for k in range(2))
            if row(0, 1) != (0, 0) or row(1, 0) != (0, 0): continue
            r0, r1 = row(0, 0), row(1, 1)
            if F.add(F.mul(r0[0], r1[1]), F.mul(neg1, F.mul(r0[1], r1[0]))) != 0: return True
    return False
def mode_cube():
    for F, name in [(Fp(2), 'F2'), (Fp(3), 'F3'), (F4(), 'F4'), (Fp(5), 'F5')]:
        G = gl2(F); sq = {F.mul(x, x) for x in F.els if x}
        nz = [x for x in F.els if x]; bad = 0; n2 = 0; tot = 0
        coefs = list(product(nz, repeat=4))
        if name == 'F5': coefs = [c for c in coefs if c[0] == 1]  # scale one coefficient to 1 (rescaling a basis vector)
        for al, be, ga, de in coefs:
            T = [[[0, 0], [0, 0]], [[0, 0], [0, 0]]]
            T[0][0][0] = al; T[0][1][1] = be; T[1][0][1] = ga; T[1][1][0] = de
            q = q2_222(F, T, G); tot += 1; n2 += q
            pred = F.char != 2 and F.mul(F.mul(al, be), F.mul(ga, de)) in sq
            bad += (q != pred)
        print('cube', name, '|GL2| =', len(G), 'tensors', tot, 'with Q = 2:', n2, 'mismatches with criterion:', bad)
        assert bad == 0
    # W has Q = 1 over the four fields; all 2x2x2 tensors over F2: Q = 2 implies nu = 2
    for F, name in [(Fp(2), 'F2'), (Fp(3), 'F3'), (F4(), 'F4'), (Fp(5), 'F5')]:
        T = [[[0, 0], [0, 0]], [[0, 0], [0, 0]]]; T[1][0][0] = T[0][1][0] = T[0][0][1] = 1
        assert not q2_222(F, T, gl2(F)); print('cube: Q(W) = 1 over', name)
    F = Fp(2); G = gl2(F); n = 0
    for bits in range(256):
        T = [[[(bits >> (4 * i + 2 * j + k)) & 1 for k in range(2)] for j in range(2)] for i in range(2)]
        if q2_222(F, T, G):
            n += 1
            assert any(T[0][j][k] and T[1][1 - j][1 - k] for j in range(2) for k in range(2))
    print('cube: all 256 tensors of format 2x2x2 over F2:', n, 'have Q = 2, each with nu = 2')

def indep_mod(r0, r1, k0, k1):
    """F2 bitmask vectors. A map C with C r0 = e0, C r1 = e1, C k0 = C k1 = 0 exists iff r0, r1 are
    linearly independent modulo span(k0, k1). (For a 2 x 2 x 2 tensor this forces k0 = k1 = 0.)"""
    K = {0, k0, k1, k0 ^ k1}
    return r0 not in K and r1 not in K and (r0 ^ r1) not in K

# ---------- intersecting supports in [3]^3 over F2 ----------
def mode_q1():
    cells = list(product(range(3), repeat=3))
    mc = maximal_cliques(cells)
    supports = set()
    for Z in mc:
        Z = sorted(Z)
        for r in range(1, len(Z) + 1):
            for S in combinations(Z, r): supports.add(S)
    # rank-2 2x3 matrices over F2 as pairs of row bitmasks
    mats = [(r0, r1) for r0 in range(1, 8) for r1 in range(1, 8) if r0 != r1]
    par = [bin(x).count('1') & 1 for x in range(8)]
    viol = 0
    for S in supports:
        # slices: M[i] = dict j -> bitmask over k
        Tm = [[0] * 3 for _ in range(3)]
        for (i, j, k) in S: Tm[i][j] |= 1 << k
        found = False
        for A in mats:
            U = []
            for r in A:
                U.append([(Tm[0][j] if r & 1 else 0) ^ (Tm[1][j] if r & 2 else 0) ^ (Tm[2][j] if r & 4 else 0) for j in range(3)])
            for B in mats:
                def row(i, j):
                    r = B[j]; return (U[i][0] if r & 1 else 0) ^ (U[i][1] if r & 2 else 0) ^ (U[i][2] if r & 4 else 0)
                if indep_mod(row(0, 0), row(1, 1), row(0, 1), row(1, 0)): found = True; break
            if found: break
        viol += found
    print('q1: intersecting supports in [3]^3:', len(supports), '(from', len(mc), 'maximal families); with Q_F2 >= 2:', viol)
    assert viol == 0

# ---------- Cauchy-Binet ----------
def det(F, M):
    n = len(M); tot = 0
    for s in permutations(range(n)):
        t = 1
        for i in range(n): t = F.mul(t, M[i][s[i]])
        inv = sum(1 for i in range(n) for j in range(i) if s[j] > s[i])
        if inv & 1 and F.char != 2: t = (F.p - t) % F.p
        tot = F.add(tot, t)
    return tot
def Pd(F, S, q, d, idx=None):
    """S dict multiindex -> value; idx = list of d index lists of length q (sub-box) or None."""
    if idx is None: idx = [list(range(q))] * d
    tot = 0; perms = list(permutations(range(q)))
    for sig in product(perms, repeat=d - 1):
        t = 1
        for i in range(q):
            key = (idx[0][i],) + tuple(idx[k + 1][sig[k][i]] for k in range(d - 1))
            v = S.get(key, 0)
            if not v: t = 0; break
            t = F.mul(t, v)
        tot = F.add(tot, t)
    return tot
def apply(F, mats, T, dims, q, d):
    cur = dict(T)
    for f in range(d):
        new = {}
        for key, v in cur.items():
            for i in range(q):
                a = mats[f][i][key[f]]
                if a:
                    k2 = key[:f] + (i,) + key[f + 1:]
                    new[k2] = F.add(new.get(k2, 0), F.mul(a, v))
        cur = {k: v for k, v in new.items() if v}
    return cur
def mode_cb():
    random.seed(7)
    for F, name, expect in [(Fp(2), 'F2', True), (F4(), 'F4', True), (Fp(3), 'F3 (control)', False)]:
        for d, q, dimsl, N in [(3, 2, [(2, 3, 4), (3, 3, 3), (4, 2, 3)], 150), (3, 3, [(3, 4, 4), (4, 4, 3), (4, 3, 5)], 40), (4, 2, [(3, 2, 3, 3), (2, 3, 3, 2)], 60)]:
            mism = 0; tot = 0
            for dims in dimsl:
                for _ in range(N):
                    dens = random.choice([0.4, 0.7, 1.0])
                    T = {c: random.choice([x for x in F.els if x]) for c in product(*[range(n) for n in dims]) if random.random() < dens}
                    mats = [[[random.choice(F.els) for _ in range(dims[f])] for _ in range(q)] for f in range(d)]
                    lhs = Pd(F, apply(F, mats, T, dims, q, d), q, d)
                    rhs = 0
                    for Js in product(*[list(combinations(range(dims[f]), q)) for f in range(d)]):
                        p = Pd(F, T, q, d, [list(J) for J in Js])
                        if not p: continue
                        for f in range(d):
                            p = F.mul(p, det(F, [[mats[f][i][j] for j in Js[f]] for i in range(q)]))
                        rhs = F.add(rhs, p)
                    tot += 1; mism += (lhs != rhs)
            print('cb', name, 'd =', d, 'q =', q, 'instances', tot, 'mismatches', mism)
            assert (mism == 0) == expect

# ---------- orbit of <3> over F2 ----------
def mode_orbit():
    vecs = range(1, 8)
    bases = [(a, b, c) for a in vecs for b in vecs for c in vecs if len({a, b, c, a ^ b}) == 4 and c not in (a, b, a ^ b)]
    assert len(bases) == 168
    perms = list(permutations(range(3)))
    # tensor = sum_i a_i (x) b_i (x) c_i ; as 3x3 array of bitmasks over k: M[x][y] = xor of c_i with a_i[x] b_i[y]
    seen = set(); bad = 0
    # first two factors: table of (a_i (x) b_i) as 9-bit masks
    def outer(a, b):
        m = 0
        for x in range(3):
            if (a >> x) & 1: m |= b << (3 * x)
        return m
    for A in bases:
        if not (A[0] < A[1] < A[2]): continue  # quotient by S3 acting on the summands
        for B in bases:
            o = [outer(A[i], B[i]) for i in range(3)]
            for C in bases:
                # slices by k: 9-bit masks
                sl = [0, 0, 0]
                for i in range(3):
                    for k in range(3):
                        if (C[i] >> k) & 1: sl[k] ^= o[i]
                key = (sl[0], sl[1], sl[2])
                if key in seen: continue
                seen.add(key)
                # P = number of (sigma, tau) with T[i, sigma i, tau i] = 1, mod 2
                p = 0
                for s in perms:
                    for t in perms:
                        if all((sl[t[i]] >> (3 * i + s[i])) & 1 for i in range(3)): p ^= 1
                bad += (p != 1)
    print('orbit: distinct tensors in GL3(F2)^3 . <3>:', len(seen), ' with P != 1:', bad)
    assert bad == 0 and len(seen) == 168 ** 3 // 6


# ---------- R220 at r = 3, s = 1 over F2 (used by R225) ----------
def q2_333(Tm):
    mats = [(r0, r1) for r0 in range(1, 8) for r1 in range(1, 8) if r0 != r1]
    for A in mats:
        U = [[(Tm[0][j] if r & 1 else 0) ^ (Tm[1][j] if r & 2 else 0) ^ (Tm[2][j] if r & 4 else 0) for j in range(3)] for r in A]
        for B in mats:
            def row(i, j):
                r = B[j]; return (U[i][0] if r & 1 else 0) ^ (U[i][1] if r & 2 else 0) ^ (U[i][2] if r & 4 else 0)
            if indep_mod(row(0, 0), row(1, 1), row(0, 1), row(1, 0)): return True
    return False
def mode_r220():
    n = 0; seen = set()
    for f in range(3):
        for v in range(1, 8):
            for M in range(512):
                T = [[0] * 3 for _ in range(3)]
                for i in range(3): T[i][i] ^= 1 << i
                for x in range(3):
                    if not (v >> x) & 1: continue
                    for y in range(3):
                        for z in range(3):
                            if (M >> (3 * y + z)) & 1:
                                c = [0, 0, 0]; c[f] = x; o = [g for g in range(3) if g != f]; c[o[0]] = y; c[o[1]] = z
                                T[c[0]][c[1]] ^= 1 << c[2]
                key = tuple(map(tuple, T))
                if key in seen: continue
                seen.add(key); n += 1
                assert q2_333(T), T
    print('r220: all', n, 'tensors <3> + C over F2 with C a slice-rank-one tensor have Q >= 2')

if __name__ == '__main__':
    m = sys.argv[1] if len(sys.argv) > 1 else 'all'
    for name, fn in [('lemmaA', mode_lemmaA), ('cube', mode_cube), ('q1', mode_q1), ('cb', mode_cb), ('orbit', mode_orbit), ('r220', mode_r220)]:
        if m in (name, 'all'): fn()
