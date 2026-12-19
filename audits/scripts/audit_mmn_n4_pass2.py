# Second AI audit, pass 2 of proofs/MMN_N4_CLAUDE.md (run 297).  Standard library only.
#   python3 audits/scripts/audit_mmn_n4_pass2.py
import itertools, random
random.seed(297)
P = 10007
def rank_mod(rows, p=P):
    rows = [r[:] for r in rows]; r = 0
    if not rows: return 0
    for c in range(len(rows[0])):
        pv = next((i for i in range(r, len(rows)) if rows[i][c] % p), None)
        if pv is None: continue
        rows[r], rows[pv] = rows[pv], rows[r]; inv = pow(rows[r][c], p - 2, p)
        rows[r] = [x * inv % p for x in rows[r]]
        for i in range(len(rows)):
            if i != r and rows[i][c] % p:
                f = rows[i][c]; rows[i] = [(a - f * b) % p for a, b in zip(rows[i], rows[r])]
        r += 1
    return r

# T1. Round 887 (not reproduced in pass 1): the 9 induced-matching pairs of experiments/s22/r886_anneal.py.
IM4 = [((0,0),(0,2),(2,0)),((0,1),(1,0),(0,0)),((1,0),(0,3),(3,1)),((1,2),(2,0),(0,1)),((1,3),(3,1),(1,1)),
       ((2,1),(1,3),(3,2)),((2,3),(3,2),(2,2)),((3,1),(1,1),(1,3)),((3,2),(2,2),(2,3))]
n = 4
supp = [((i, j), (j, k), (k, i)) for i in range(n) for j in range(n) for k in range(n)]
ok_cells = all(c in supp for c in IM4)
distinct = all(len({c[a] for c in IM4}) == 9 for a in range(3))
vals = [{c[a] for c in IM4} for a in range(3)]
induced = not any(y not in IM4 and all(y[a] in vals[a] for a in range(3)) for y in supp)
# X_a = E_{i j}, Z_b = E_{j' k'}: product E_{i k'} if j = j', else 0.
diag = {(c[0][0], c[1][1]) for c in IM4}
off = {(a[0][0], b[1][1]) for a in IM4 for b in IM4 if a != b and a[0][1] == b[1][0]}
print("T1 IM4: cells of supp<4,4,4>:", ok_cells, " distinct values:", distinct, " induced:", induced)
print("   diagonal products: %d distinct unit matrices; off-diagonal products span the unit matrices of %d entries;"
      % (len(diag), len(off)), "disjoint:", not (diag & off), " union is all 16 entries:", len(diag | off) == 16)

# T2. Value quoted in round 892: GR(<n-1,n,n>) = n(n-1) - floor((n-1)^2/4) (5, 10, 16), rederived as
#     codim {(X, Y): XY = 0}, X of size e x h, Y of size h x l: dim = max_r r(e+h-r) + (h-r) l.
def gr(e, h, l): return e * h + h * l - max(r * (e + h - r) + (h - r) * l for r in range(min(e, h) + 1))
print("T2 codim{XY = 0} for <n-1,n,n>, n = 3, 4, 5:", [gr(m - 1, m, m) for m in (3, 4, 5)],
      " formula:", [m * (m - 1) - (m - 1) ** 2 // 4 for m in (3, 4, 5)],
      " all orders of the three formats agree:", all(len({gr(*p) for p in itertools.permutations((m - 1, m, m))}) == 1 for m in (3, 4, 5)),
      " <n,n,n>:", [gr(m, m, m) for m in (2, 3, 4, 5)])
#     point count over F_2 for (e,h,l) = (2,3,3): |{XY = 0}| against sum_r N_r q^{(h-r) l}
q = 2; cnt = 0
for X in itertools.product(range(2), repeat=6):
    rows = [X[0:3], X[3:6]]
    # kernel of X in F_2^3
    ker = [y for y in itertools.product(range(2), repeat=3) if all(sum(a * b for a, b in zip(r, y)) % 2 == 0 for r in rows)]
    cnt += len(ker) ** 3
N = [1, (q**2 - 1) * (q**3 - 1) // (q - 1), (q**3 - 1) * (q**3 - q)]
print("   |{(X,Y): XY = 0}| over F_2 for <2,3,3>: %d  formula: %d  (q^10 = %d: dimension 10, codimension 5)"
      % (cnt, sum(N[r] * q ** ((3 - r) * 3) for r in range(3)), q ** 10))

# T3. Round 892 "4 <= Q(<3,3,2>)": induced matching number of supp<3,3,2> (cells ((i,j),(j,k),(k,i)), k in {0,1}).
s332 = [((i, j), (j, k), (k, i)) for i in range(3) for j in range(3) for k in range(2)]
def im(S, cells):
    if any(len({c[a] for c in S}) < len(S) for a in range(3)): return False
    v = [{c[a] for c in S} for a in range(3)]
    return not any(y not in S and all(y[a] in v[a] for a in range(3)) for y in cells)
nu = max(k for k in range(1, 7) if any(im(S, s332) for S in itertools.combinations(s332, k)))
print("T3 nu_ind(supp<3,3,2>) =", nu, " example:", next(S for S in itertools.combinations(s332, nu) if im(S, s332)))

# T4. Third proof of R215 (auditor note of run 297): rank R(Phi) <= n rank(Phi') for R = X^T diag(Phi',..,Phi') Z'.
for m in (3, 4):
    r = m * (m - 1); worst = 0; gen = 0
    X = [[random.randrange(P) for _ in range(r)] for _ in range(m * m)]       # n^2 x r
    Z = [[random.randrange(P) for _ in range(r)] for _ in range(m * (m - 1))]  # n(n-1) x r
    def R(Phi):
        D = [[0] * (m * (m - 1)) for _ in range(m * m)]
        for g in range(m):
            for i in range(m):
                for j in range(m - 1): D[g * m + i][g * (m - 1) + j] = Phi[i][j]
        DZ = [[sum(D[i][k] * Z[k][j] for k in range(m * (m - 1))) % P for j in range(r)] for i in range(m * m)]
        return [[sum(X[k][i] * DZ[k][j] for k in range(m * m)) % P for j in range(r)] for i in range(r)]
    for _ in range(10):
        a = [random.randrange(1, P) for _ in range(m)]; b = [random.randrange(1, P) for _ in range(m - 1)]
        worst = max(worst, rank_mod(R([[x * y % P for y in b] for x in a])))
    gen = rank_mod(R([[random.randrange(P) for _ in range(m - 1)] for _ in range(m)]))
    print("T4 n = %d, r = %d: rank R at rank-one Phi' (max of 10) = %d (<= n = %d < r); at generic Phi': %d" % (m, r, worst, m, gen))
