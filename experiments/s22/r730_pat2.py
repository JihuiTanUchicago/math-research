# Round 730: zero-pattern relaxation of 'T_Z restricts to <r>' (over any field). Variables: nonzero status of
# A[i,a], B[j,b], C[k,c]. For each output (i,j,k): the sum over cells x of A[i,a_x] B[j,b_x] C[k,c_x] equals
# delta_ijk, so: a diagonal entry needs some nonzero term; an off-diagonal entry cannot have exactly one nonzero term.
# Plus rank conditions: each factor's pattern contains an r-matching (necessary for rank r).
# UNSAT for r => Q(T_Z) < r over every field (for every choice of nonzero coefficients).
import itertools
from pysat.solvers import Minisat22
def pattern_Q_ge(H, r):
    dims = [1 + max(x[f] for x in H) for f in range(3)]
    cnt = [0]
    def new():
        cnt[0] += 1; return cnt[0]
    V = [[[new() for v in range(dims[f])] for i in range(r)] for f in range(3)]
    cl = []
    for i, j, k in itertools.product(range(r), repeat=3):
        ts = []
        for a, b, c in H:
            t = new(); x, y, z = V[0][i][a], V[1][j][b], V[2][k][c]
            cl.extend([[-t, x], [-t, y], [-t, z], [t, -x, -y, -z]]); ts.append(t)
        if i == j == k: cl.append(ts)
        else:
            for t in ts: cl.append([-t] + [u for u in ts if u != t])
    # rank r of each factor: a perfect matching of the r rows into distinct columns within the nonzero pattern
    for f in range(3):
        if dims[f] < r: return False
        P = [[new() for v in range(dims[f])] for i in range(r)]
        for i in range(r):
            cl.append(P[i]); cl.extend([[-P[i][v], V[f][i][v]] for v in range(dims[f])])
        for v in range(dims[f]): cl.extend([[-P[i][v], -P[i2][v]] for i, i2 in itertools.combinations(range(r), 2)])
    with Minisat22(bootstrap_with=cl) as S: return S.solve()
if __name__ == '__main__':
    import sys, random, time
    from collections import Counter
    import r663_claw as R
    from r666_lin import tight_lp
    rng = random.Random(int(sys.argv[1])); T = float(sys.argv[2]); st = Counter(); t0 = time.time()
    while time.time() - t0 < T:
        n = rng.randint(3, 6); m = rng.randint(4, min(12, n * n)); Hs = set()
        while len(Hs) < m:
            a, b = rng.randrange(n), rng.randrange(n); Hs.add((a, b, 3 * n - a - b))
        H = list(Hs)
        if max(max(Counter(e[f] for e in H).values()) for f in range(3)) > 2: continue
        H, dims = R.relabel(H)
        if not tight_lp(H): continue
        nu = R.nuind(H)
        if nu + 1 > min(dims): st['nu = min dim'] += 1; continue
        st[('pattern certifies Q <= nu_ind (UNSAT at nu+1)', not pattern_Q_ge(H, nu + 1))] += 1
    print('STATS', dict(st))
