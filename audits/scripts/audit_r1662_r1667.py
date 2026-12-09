#!/usr/bin/env python3
"""Audit run 138: MILESTONE_B Sections 527 (R703), 528 (R704, F354), 529.1 (R705), 532 (R708).
Independent code (value tables and finite differences). Python 3 standard library only.
Usage: python3 audits/scripts/audit_r1662_r1667.py      (about 1 minute)

A  R703: span of REAL(S(B, B2)).  A1: exact span over ALL pairs (bilinearity: basis pairs), N = 4..8.
   A2: the three generator types are exactly the unit vectors of D, C, Q.  A3: span over ALL rank-1
   pairs (u u^T, v v^T), N = 4..7, and the three explicit rank-1 generators.  A4: S(B, B) = 0, all B at N = 4.
   A5: phase level: T of e((2qt+W)(2qt2+W2)/8) from the value table, all 4-index entries, against REAL(S).
B  R704: T of e(lt/16) from the value table = l^4 at all vector quadruples (N = 4 all l, sample of h;
   N = 5, 6 unit indices, all l); e(|x|/16) diagonal.
C  F354 against the wording of C1493b: l^4 vanishes on (ker l)^4 (so it is a legal remainder).
D  R705: T of e(l c / 2) = SL(l, T3), random vectors and all unit indices, N = 4, 5.
E  R708: T_P(x, x, y, z) = T3(2P)(x, y, z), random non-classical quartic P, N = 4, 5; ker Phi.
F  C1496 (open conjecture of R709): exhaustive test for n <= 3, m <= 3 and n = 4, m = 2.
"""
import itertools, random
from math import comb
rng = random.Random(138)
par = lambda v: bin(v).count("1") & 1

def dconst(tab, hs, M, N):
    t = tab
    for h in hs: t = [(t[x ^ h] - t[x]) % M for x in range(1 << N)]
    return t[0] if all(v == t[0] for v in t) else None

def rank(rows):
    basis = {}; r = 0
    for x in rows:
        while x:
            h = x.bit_length()
            if h in basis: x ^= basis[h]
            else: basis[h] = x; r += 1; break
    return r

def Sf(B, B2, i, j, k, l):
    v = 0
    for (p, q), (r, s) in (((i, j), (k, l)), ((i, k), (j, l)), ((i, l), (j, k))):
        v ^= (B[p][q] & B2[r][s]) ^ (B2[p][q] & B[r][s])
    return v

def real_vec(N, B, B2):
    """coordinates (D, C, Q, L) of REAL(S(B, B2)) as a list."""
    v = [Sf(B, B2, a, b, c, d) for a, b, c, d in itertools.combinations(range(N), 4)]
    v += [Sf(B, B2, a, a, b, c) ^ Sf(B, B2, b, b, a, c) ^ Sf(B, B2, c, c, a, b) for a, b, c in itertools.combinations(range(N), 3)]
    v += [Sf(B, B2, a, a, b, b) for a, b in itertools.combinations(range(N), 2)]
    v += [0] * N
    return v
toint = lambda v: int(''.join(map(str, v)), 2)

def sym_basis(N):
    out = []
    for i in range(N):
        for j in range(i, N):
            B = [[0] * N for _ in range(N)]; B[i][j] = B[j][i] = 1; out.append(B)
    return out
def r1(N, u): return [[(u >> i) & (u >> j) & 1 for j in range(N)] for i in range(N)]

print("A  R703")
for N in range(4, 9):
    bs = sym_basis(N)
    vs = [toint(real_vec(N, B, B2)) for B in bs for B2 in bs]
    nD, nC, nQ = comb(N, 4), comb(N, 3), comb(N, 2)
    print("  A1 N=%d: span over all pairs (exact, by bilinearity) = %d, D+C+Q = %d, total = %d" % (N, rank(vs), nD + nC + nQ, nD + nC + nQ + N))
    assert rank(vs) == nD + nC + nQ
# A2 generators are exact unit vectors
N = 6; bad = 0
def E(N, a, b):
    B = [[0] * N for _ in range(N)]; B[a][b] = B[b][a] = 1; return B
idxD = list(itertools.combinations(range(N), 4)); idxC = list(itertools.combinations(range(N), 3)); idxQ = list(itertools.combinations(range(N), 2))
for n, (a, b, c, d) in enumerate(idxD):
    for (p, q), (r, s) in (((a, b), (c, d)), ((a, c), (b, d)), ((a, d), (b, c))):
        v = real_vec(N, E(N, p, q), E(N, r, s)); bad += (sum(v) != 1 or v[n] != 1)
for n, (a, b, c) in enumerate(idxC):
    for x, (y, z) in ((a, (b, c)), (b, (a, c)), (c, (a, b))):
        v = real_vec(N, E(N, x, x), E(N, y, z)); bad += (sum(v) != 1 or v[len(idxD) + n] != 1)
for n, (a, b) in enumerate(idxQ):
    v = real_vec(N, E(N, a, a), E(N, b, b)); bad += (sum(v) != 1 or v[len(idxD) + len(idxC) + n] != 1)
print("  A2 N=6: generators (E_ab,E_cd), (diag e_a,E_bc), (diag e_a,diag e_b) not equal to a single unit vector:", bad)
assert bad == 0
for N in range(4, 8):
    vs = [toint(real_vec(N, r1(N, u), r1(N, v))) for u in range(1, 1 << N) for v in range(u + 1, 1 << N)]
    print("  A3 N=%d: span over ALL rank-1 pairs = %d of %d" % (N, rank(vs), comb(N, 4) + comb(N, 3) + comb(N, 2)))
    assert rank(vs) == comb(N, 4) + comb(N, 3) + comb(N, 2)
# explicit rank-1 generators: (e_a, e_b) -> Q_ab only; (e_a, e_b+e_c) -> C_abc + Q; (e_a+e_b, e_c+e_d) -> D_abcd + C + Q
N = 7; bad = 0
nD, nC = comb(N, 4), comb(N, 3)
for a, b, c, d in itertools.permutations(range(N), 4):
    v = real_vec(N, r1(N, 1 << a), r1(N, 1 << b)); bad += (sum(v) != 1)
    v = real_vec(N, r1(N, 1 << a), r1(N, (1 << b) | (1 << c))); bad += (sum(v[:nD]) != 0 or sum(v[nD:nD + nC]) != 1)
    v = real_vec(N, r1(N, (1 << a) | (1 << b)), r1(N, (1 << c) | (1 << d))); bad += (sum(v[:nD]) != 1)
    if a > 2: break
print("  A3 explicit triangular rank-1 generators, failures:", bad); assert bad == 0
N = 4; bad = 0
for bits in range(1 << 10):
    B = [[0] * N for _ in range(N)]; k = 0
    for i in range(N):
        for j in range(i, N): B[i][j] = B[j][i] = (bits >> k) & 1; k += 1
    bad += any(Sf(B, B, *q) for q in itertools.product(range(N), repeat=4))
print("  A4 N=4: symmetric B (all 1024) with S(B,B) != 0 at some index:", bad); assert bad == 0

def T_units(tab, M, N):
    """all entries T[i,j,k,l] in {0,1} from the fourth difference (value M/2 <-> 1); None if not constant."""
    T = {}
    for q in itertools.combinations_with_replacement(range(N), 4):
        c = dconst(tab, [1 << i for i in q], M, N)
        if c not in (0, M // 2): return None
        T[q] = 1 if c else 0
    return T
def rand_sym(N):
    B = [[0] * N for _ in range(N)]
    for i in range(N):
        for j in range(i, N): B[i][j] = B[j][i] = rng.randrange(2)
    return B
def Ptab(N, B):
    """integer values of 2 qt + W with random lifts (A mod 4 -> 2A mod 8, w mod 8)."""
    al = {(i, j): B[i][j] + 2 * rng.randrange(2) for i in range(N) for j in range(i + 1, N)}
    w = [B[i][i] + 2 * rng.randrange(4) for i in range(N)]
    return [2 * sum(c for (i, j), c in al.items() if (x >> i) & (x >> j) & 1) + sum(w[i] for i in range(N) if (x >> i) & 1) for x in range(1 << N)]
mism = ent = 0
for N, trials in ((4, 30), (5, 12)):
    for t in range(trials):
        if t % 3 == 0: B, B2 = r1(N, rng.randrange(1, 1 << N)), r1(N, rng.randrange(1, 1 << N))
        else: B, B2 = rand_sym(N), rand_sym(N)
        P, P2 = Ptab(N, B), Ptab(N, B2)
        T = T_units([(P[x] * P2[x]) % 8 for x in range(1 << N)], 8, N)
        assert T is not None
        rv = real_vec(N, B, B2); n = 0
        for q in itertools.combinations(range(N), 4): ent += 1; mism += T[q] != rv[n]; n += 1
        for a, b, c in itertools.combinations(range(N), 3):
            for q in ((a, a, b, c), (a, b, b, c), (a, b, c, c)): ent += 1; mism += T[q] != rv[n]
            n += 1
        for a, b in itertools.combinations(range(N), 2):
            for q in ((a, a, a, b), (a, a, b, b), (a, b, b, b)): ent += 1; mism += T[q] != rv[n]
            n += 1
        for a in range(N): ent += 1; mism += T[(a, a, a, a)] != 0
print("  A5 phase level (N = 4, 5; random and rank-1 pairs, random lifts): entries %d, mismatches %d" % (ent, mism)); assert mism == 0

print("B  R704")
def lt_tab(N, l): return [par(x & l) for x in range(1 << N)]
mism = ent = 0
N = 4
for l in range(1, 1 << N):
    tab = lt_tab(N, l)
    for _ in range(1500):
        hs = [rng.randrange(1 << N) for _ in range(4)]
        c = dconst(tab, hs, 16, N); ent += 1
        want = 8 * (par(hs[0] & l) & par(hs[1] & l) & par(hs[2] & l) & par(hs[3] & l))
        mism += (c != want)
print("  N=4, all 15 l, random vector quadruples: entries %d, mismatches (incl. non-constant) %d" % (ent, mism)); assert mism == 0
for N in (5, 6):
    mism = ent = 0
    for l in (range(1, 1 << N) if N == 5 else [rng.randrange(1, 1 << N) for _ in range(12)] + [(1 << N) - 1]):
        T = T_units(lt_tab(N, l), 16, N); assert T is not None
        for q, v in T.items(): ent += 1; mism += v != all((l >> i) & 1 for i in q)
    print("  N=%d unit indices: entries %d, mismatches %d" % (N, ent, mism)); assert mism == 0
for N in (4, 5, 6):
    T = T_units([bin(x).count("1") % 16 for x in range(1 << N)], 16, N)
    bad = sum(v != (len(set(q)) == 1) for q, v in T.items())
    print("  e(|x|/16) N=%d: entries differing from the diagonal: %d" % (N, bad)); assert bad == 0

print("C  F354 versus C1493b")
N = 6; l = (1 << N) - 1; ker = [x for x in range(1 << N) if not par(x & l)]
print("  l = all-ones, N = 6: l^4 vanishes on (ker l)^4 (codimension 1): True by definition; |ker l| =", len(ker))

print("D  R705")
def cubic_tab(N):
    mons = [m for m in range(1 << N) if bin(m).count("1") <= 3 and rng.randrange(2)]
    return [sum((x & m) == m for m in mons) & 1 for x in range(1 << N)]
mism = ent = 0
for N, trials in ((4, 15), (5, 8)):
    for _ in range(trials):
        c = cubic_tab(N); l = rng.randrange(1, 1 << N)
        prod = [par(x & l) & c[x] for x in range(1 << N)]
        quads = [tuple(1 << i for i in q) for q in itertools.product(range(N), repeat=4)] if N == 4 else []
        quads += [tuple(rng.randrange(1 << N) for _ in range(4)) for _ in range(300)]
        for hs in quads:
            lhs = dconst(prod, hs, 2, N); want = 0
            for i in range(4):
                t3 = dconst(c, [hs[j] for j in range(4) if j != i], 2, N); assert t3 is not None
                want ^= par(hs[i] & l) & t3
            ent += 1; mism += lhs != want
print("  T(e(l c/2)) = SL(l, T3): entries %d, mismatches (incl. non-constant) %d" % (ent, mism)); assert mism == 0

print("E  R708")
mism = ent = 0; alt_bad = 0
for N, trials in ((4, 12), (5, 6)):
    for _ in range(trials):
        # P = sum c_S x^S / 2^(5-|S|), numerators mod 16
        co = {m: rng.randrange(16) for m in range(1, 1 << N) if bin(m).count("1") <= 4}
        tab = [sum(c * (1 << (bin(m).count("1") - 1)) for m, c in co.items() if (x & m) == m) % 16 for x in range(1 << N)]
        tab2 = [(2 * v) % 16 for v in tab]
        for _ in range(400):
            x, y, z = (rng.randrange(1 << N) for _ in range(3))
            a = dconst(tab, [x, x, y, z], 16, N); b = dconst(tab2, [x, y, z], 16, N)
            assert a in (0, 8) and b in (0, 8); ent += 1; mism += a != b
        # ker Phi: Phi(T) = 0 iff all coefficients with |S| <= 3 are even (classical quartic + degree <= 3)
        T = T_units(tab, 16, N)
        phi0 = all(v == 0 for q, v in T.items() if len(set(q)) < 4)
        cls = all(c % 2 == 0 for m, c in co.items() if bin(m).count("1") <= 3)
        alt_bad += phi0 != cls
print("  Phi(T_P)(x,y,z) = T3(2P)(x,y,z): entries %d, mismatches %d" % (ent, mism)); assert mism == 0
print("  'T alternating iff C, Q, L even' disagreements:", alt_bad); assert alt_bad == 0
print("ALL CHECKS PASSED")

# F  R709 / C1496 (open conjecture; hostile exhaustive test): for every space of symmetric matrices over F2
#    spanned by m matrices, Pr[B = 0] = E_lambda 2^(-rank(lambda B)) <= (3/4)^(rank D), D = diagonal map.
print("F  C1496 exhaustive (n = 2: m <= 3; n = 3: m <= 3; n = 4: m = 2)")
from fractions import Fraction
def sym_list(n):
    pos = [(i, j) for i in range(n) for j in range(i, n)]
    out = []
    for bits in range(1 << len(pos)):
        rows = [0] * n; diag = 0
        for k, (i, j) in enumerate(pos):
            if (bits >> k) & 1:
                rows[i] |= 1 << j; rows[j] |= 1 << i
                if i == j: diag |= 1 << i
        out.append((rank(rows), diag))
    return out
for n, m in ((2, 2), (2, 3), (3, 2), (3, 3), (4, 2)):
    sl = sym_list(n); K = len(sl); viol = 0; worst = Fraction(0); eq = 0
    rk = [r for r, d in sl]; dg = [d for r, d in sl]
    pw = [Fraction(1, 1 << r) for r in range(n + 1)]
    for tup in itertools.combinations_with_replacement(range(K), m):
        tot = 0  # sum over lambda of 2^(n - rank), integer
        for lam in range(1 << m):
            s = 0
            for i in range(m):
                if (lam >> i) & 1: s ^= tup[i]
            tot += 1 << (n - rk[s])
        d = rank([dg[i] for i in tup])
        # Pr = tot / 2^(m+n) <= 3^d / 4^d  <=>  tot * 4^d <= 3^d * 2^(m+n)
        lhs = tot * 4 ** d; rhs = 3 ** d << (m + n)
        viol += lhs > rhs; eq += (lhs == rhs and d > 0)
    print("  n=%d m=%d: violations %d, equality cases with d > 0: %d" % (n, m, viol, eq))
    assert viol == 0
print("ALL CHECKS PASSED (F)")
