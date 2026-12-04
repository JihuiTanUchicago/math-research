# Auditor's checks for proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_07.md (LB25 upper
# bound, LB26). Standard library only; does not import repository code.
# Variables 0..11 = x0 x1 x2 y0 y1 y2 z0 z1 z2 w0 w1 w2; a quadric mask has
# bit i for the i-th pair of itertools.combinations(range(12), 2).
from itertools import combinations, permutations, product
import random
PAIRS = [(1 << i) | (1 << j) for i, j in combinations(range(12), 2)]
def dec(m): return {PAIRS[i] for i in range(66) if m >> i & 1}
def mul(a, b):
    out = set()
    for u in a:
        for v in b:
            if not u & v: out ^= {u | v}
    return out
def rank(vecs):
    piv = {}; r = 0
    for v in vecs:
        v = set(v)
        while v:
            m = max(v)
            if m in piv: v ^= piv[m]
            else: piv[m] = v; r += 1; break
    return r
Q = {(1 << a) | (1 << 3 + b) | (1 << 6 + (a + b) % 3) | (1 << 9 + (a + 2 * b) % 3) for a in range(3) for b in range(3)}
X = 7
# 1. five-product certificate
cert = [(1310744,576495953855381504),(134234116,9077567998918656),(786436,576462968506548224),(268443664,2305843558969507840),(540545044,576460778073227264)]
s = set()
for a, b in cert: s ^= mul(dec(a), dec(b))
print("certificate multiplies back to Q3:", s == Q)
print("first factors mixed (exactly one x):", all(bin(m & X).count("1") == 1 for a, _ in cert for m in dec(a)))
print("second factors pure (no x):", all(m & X == 0 for _, b in cert for m in dec(b)))
B5 = [dec(b) for _, b in cert]
print("dim of the span of the second factors:", rank(B5))
T = [{m & ~X for m in Q if m >> a & 1} for a in range(3)]
gens = [mul({1 << v}, b) for v in range(3, 12) for b in B5]
r0 = rank(gens)
print("T_a in W*B5:", [rank(gens + [t]) == r0 for t in T])
# 2. monomial automorphisms of the code induce all 24 coordinate permutations and preserve Q3
C = {(a, b, (a + b) % 3, (a + 2 * b) % 3) for a in range(3) for b in range(3)}
ok = 0
for p in permutations(range(4)):
    found = False
    for sg in product((1, 2), repeat=4):
        if {tuple(sg[i] * c[p[i]] % 3 for i in range(4)) for c in C} == C:
            # variable map: group p[i], index v -> group i, index sg[i]*v
            vm = {3 * p[i] + v: 3 * i + sg[i] * v % 3 for i in range(4) for v in range(3)}
            img = {sum(1 << vm[k] for k in range(12) if m >> k & 1) for m in Q}
            assert img == Q
            found = True; break
    ok += found
print("coordinate permutations realized by a variable permutation fixing Q3:", ok, "of 24")
# 3. the rank-eight witness: projection dimensions and pure lift ranks
F = [13918220,818701580,35184506306580,9077567999967512,2199291691032,2305843558969770508,9126805516,576460769483818004]
s = set()
for i in range(0, 8, 2): s ^= mul(dec(F[i]), dec(F[i + 1]))
print("rank-eight witness multiplies back to Q3:", s == Q)
for g in range(4):
    kill = 7 << 3 * g
    f = [{m for m in dec(x) if not m & kill} for x in F]
    rho = rank(f)
    # pure lift R = sum f_{2i} ^ f_{2i+1}: rank of its contraction matrix
    rows = {}
    for i in range(0, 8, 2):
        for m in f[i]: rows[m] = rows.get(m, set()) ^ f[i + 1]
        for m in f[i + 1]: rows[m] = rows.get(m, set()) ^ f[i]
    print("delete group", "xyzw"[g], ": rho =", rho, ", pure lift rank =", rank(rows.values()))
# 4. LB26: rank of a symplectic form restricted to a subspace; all (rho, r) for dim 6
import itertools
J = [[0]*6 for _ in range(6)]
for i in range(3): J[2*i][2*i+1] = J[2*i+1][2*i] = 1
seen = set()
def rk(M):
    M = [sum(b << j for j, b in enumerate(r)) for r in M]; r = 0
    for c in range(8):
        p = next((i for i in range(r, len(M)) if M[i] >> c & 1), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]
        for i in range(len(M)):
            if i != r and M[i] >> c & 1: M[i] ^= M[r]
        r += 1
    return r
random.seed(1)
for _ in range(20000):
    k = random.randint(0, 6)
    U = [[random.randint(0, 1) for _ in range(6)] for _ in range(k)]
    rho = rk(U) if U else 0
    G = [[sum(U[a][i] * J[i][j] * U[b][j] for i in range(6) for j in range(6)) % 2 for b in range(k)] for a in range(k)]
    seen.add((rho, rk(G) if G else 0))
print("(rho, r) pairs seen for subspaces of a 6-dim symplectic space:", sorted(seen))
print("with rho >= 4:", sorted(x for x in seen if x[0] >= 4))
# 5. LB26 rank-two case: FG = 0, F, G independent quadrics => combined support <= 4.
#    Exhaustive in 5 variables for F in normal form (h = 1, 2); random in 7 variables for h = 3.
def supp(vs, n):
    # dimension of the minimal U with all vs in Lambda^2 U = rank of contraction maps
    rows = []
    for v in vs:
        for i in range(n):
            rows.append({m ^ (1 << i) for m in v if m >> i & 1})
    return rank(rows)
n = 5; P5 = [(1 << i) | (1 << j) for i, j in combinations(range(n), 2)]
bad = 0; cnt = 0
for Fq in ({3}, {3, 12}):
    for gm in range(1, 1 << len(P5)):
        G = {P5[i] for i in range(len(P5)) if gm >> i & 1}
        if G == Fq: continue
        if not mul(Fq, G):
            cnt += 1
            if supp([Fq, G], n) > 4: bad += 1
print("n = 5, F = e1f1 or e1f1+e2f2: pairs with FG = 0:", cnt, "; with combined support > 4:", bad)
n = 7; P7 = [(1 << i) | (1 << j) for i, j in combinations(range(n), 2)]
F3 = {3, 12, 48}; sol = 0
# G with F3*G = 0: linear system, solve by brute force over the kernel
cols = [mul(F3, {p}) for p in P7]
# kernel via elimination with tags
piv = {}; ker = []
for i, c in enumerate(cols):
    v = set(c); t = {i}
    while v:
        m = max(v)
        if m in piv: v ^= piv[m][0]; t ^= piv[m][1]
        else: piv[m] = (v, t); break
    if not v: ker.append({P7[j] for j in t})
print("n = 7, F of rank 6: kernel of G -> FG is spanned by", ["F" if k == F3 else sorted(k) for k in ker])
