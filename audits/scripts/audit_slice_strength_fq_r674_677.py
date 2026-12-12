# Audit run 172: proofs/SLICE_STRENGTH_FQ_CLAUDE.md rounds 674 to 677 (value-deletion rule, format reduction,
# structure of full restrictions, steps (1) to (8) of round 677).  Python 3 standard library only.
import itertools, random, sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from audit_slice_strength_fq_r645_655 import Qge, rank_mod
from audit_slice_strength_fq_r656_665 import value_degree, nu_ind, compress
T0 = time.time()
p = 2
def inv_mod2(A):
    n = len(A); M = [list(A[i]) + [int(i == j) for j in range(n)] for i in range(n)]
    for c in range(n):
        pv = next(i for i in range(c, n) if M[i][c]); M[c], M[pv] = M[pv], M[c]
        for i in range(n):
            if i != c and M[i][c]: M[i] = [a ^ b for a, b in zip(M[i], M[c])]
    return [r[n:] for r in M]
def matmul(X, Y): return [[sum(X[i][k] * Y[k][j] for k in range(len(Y))) % 2 for j in range(len(Y[0]))] for i in range(len(X))]
def normalise(cells, dims, d, B, C):
    # slices S_q = B T_q C^T (d x d); the pencil has exactly d rank-one members u_m w_m^T; send u_m, w_m to e_m
    S = [[[0] * d for _ in range(d)] for _ in range(d)]
    for (a, b, c) in cells:
        for j in range(d):
            if B[j][b]:
                for l in range(d):
                    if C[l][c]: S[a][j][l] ^= 1
    us, ws = [], []
    for v in itertools.product(range(2), repeat=d):
        if not any(v): continue
        Mv = [[sum(v[q] * S[q][j][l] for q in range(d)) % 2 for l in range(d)] for j in range(d)]
        if rank_mod(Mv, 2) == 1:
            row = next(r for r in Mv if any(r)); us.append([int(any(r)) for r in Mv]); ws.append(row)
    assert len(us) == d
    U = [[us[m][j] for m in range(d)] for j in range(d)]; Wm = [[ws[m][j] for m in range(d)] for j in range(d)]
    return matmul(inv_mod2(U), B), matmul(inv_mod2(Wm), C)
def random_tight(rng, d, nb, k):
    # cells (a, b, c) with a + b + c = 0, a in a set of d integers, b in a set of nb integers: tight by construction
    As = rng.sample(range(0, 40), d); Bs = rng.sample(range(0, 40), nb)
    cells = set()
    while len(cells) < k: cells.add((rng.choice(As), rng.choice(Bs)))
    return sorted((a, b, -a - b) for a, b in cells)
def unitvec(v):
    s = [i for i, x in enumerate(v) if x]
    return s[0] if len(s) == 1 else None
def main(N=4000, seed=1):
    rng = random.Random(seed)
    st = dict(supports=0, full=0, lemmaF_fail=0, slices_not_diag=0, singletons=0, s1_fail=0, s2_checked=0, s2_fail=0,
              s3_fail=0, s6_groups=0, s6_fail=0, s6_Mii0=0, s7_cases=0, s7_fail=0, s8_cases=0, s8_fail=0, zminus_x_fail=0, fmt_fail=0)
    while st['supports'] < N:
        d = rng.choice((2, 3)); nb = rng.randint(d, 5); k = rng.randint(d, 2 * d)
        Z = random_tight(rng, d, nb, k)
        if value_degree(Z) > 2: continue
        cells, dims = compress(Z)
        if dims[0] != d or min(dims) < d: continue
        st['supports'] += 1
        w = Qge({x: 1 for x in cells}, dims, d, p)
        if w is None: continue
        st['full'] += 1
        if nu_ind(cells) != d: st['lemmaF_fail'] += 1; print('LEMMA F FAILS', cells)
        A, B, C = w                      # Qge returns a restriction EQUIVALENT to <d>; A is the identity (RREF, d x d)
        assert A == [[int(i == j) for j in range(d)] for i in range(d)]
        B, C = normalise(cells, dims, d, B, C)
        bvec = lambda x: [B[j][x[1]] for j in range(d)]
        cvec = lambda x: [C[j][x[2]] for j in range(d)]
        groups = {}
        for x in cells: groups.setdefault(x[0], []).append(x)
        M = {}
        for q, G in groups.items():
            M[q] = [[sum(bvec(x)[j] * cvec(x)[l] for x in G) % 2 for l in range(d)] for j in range(d)]
            if any(M[q][j][l] for j in range(d) for l in range(d) if j != l): st['slices_not_diag'] += 1
        D = [[M[q][j][j] for j in range(d)] for q in range(d)]
        if rank_mod(D, 2) != d: st['fmt_fail'] += 1        # round 675: matrix of diagonals invertible
        for q, G in groups.items():
            if len(G) != 1: continue
            x = G[0]; st['singletons'] += 1
            i = unitvec(bvec(x))
            if i is None or unitvec(cvec(x)) != i: st['s1_fail'] += 1; continue
            y = [u for u in cells if u != x and u[1] == x[1]]; wv = [u for u in cells if u != x and u[2] == x[2]]
            for u in y + wv:
                st['s2_checked'] += 1
                if len(groups[u[0]]) != 2: st['s2_fail'] += 1
            if y and wv and y[0][0] == wv[0][0]: st['s3_fail'] += 1
            # (3): Z - {x, y, w} and Z - x are full with d - 1 a-values
            for rem in ([x] + y + wv, [x]):
                Z1 = [u for u in cells if u not in rem]
                if d - 1 == 0: continue
                c1, d1 = compress(Z1) if Z1 else ([], (0, 0, 0))
                if not Z1 or d1[0] != d - 1 or Qge({u: 1 for u in c1}, d1, d - 1, p) is None:
                    st['s3_fail' if len(rem) > 1 else 'zminus_x_fail'] += 1
            # (6) to (8) for y (b-side) -- and for w with the roles of b and c exchanged
            for (u_list, vec1, vec2, f1, f2) in ((y, bvec, cvec, 1, 2), (wv, cvec, bvec, 2, 1)):
                if not u_list: continue
                yy = u_list[0]; G2 = [u for u in groups[yy[0]] if u != yy]
                if not G2: continue
                y2 = G2[0]; st['s6_groups'] += 1
                s2 = set(l for l, v in enumerate(vec1(y2)) if v)
                j = unitvec(vec2(y2))
                if not (s2 - {i}) or j is None or j == i or not s2 <= {i, j} or j not in s2 or not set(l for l, v in enumerate(vec2(yy)) if v) <= {i, j}:
                    st['s6_fail'] += 1; continue
                cy = vec2(yy)
                if (unitvec(cy) == i or not any(cy)) != (vec1(y2)[i] == 0) and any(cy): st['s6_fail'] += 1
                if vec1(y2)[i] == 0:
                    st['s7_cases'] += 1
                    if any(cy) and unitvec(cy) != i: st['s7_fail'] += 1
                else:
                    st['s8_cases'] += 1
                    if cy[i] == 0: st['s6_Mii0'] += 1          # support of c_y is {j} only (M_ii = 0)
                    t = [u for u in cells if u != yy and u[f2] == yy[f2]]
                    # t survives in Z'' iff its other value's vector is not a multiple of e_i; then its a-group must have two cells
                    if t:
                        tv = vec1(t[0]); alive = any(v for l, v in enumerate(tv) if l != i)
                        if alive and len(groups[t[0][0]]) != 2: st['s8_fail'] += 1
    print('rounds 675 to 677 on Qge witnesses over F2:'); print(' ', st); print('  [%.0fs]' % (time.time() - T0))
    # round 675 sanity checks
    T = {(0,0,0): 1, (1,1,1): 1, (2,2,2): 1, (0,1,2): 1}
    print('  Q(<3> + e_012) >= 3 over F2:', Qge(T, (3, 3, 3), 3, 2) is not None, ' over F3:', Qge(T, (3, 3, 3), 3, 3) is not None)
if __name__ == '__main__':
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 4000)
