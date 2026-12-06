# Audit run 60 (second AI audit). Rounds 1109 to 1113.
# Modes:
#   cnf   : number of maximal K-clique-free graphs on N labelled vertices (= minimum CNF size of K-Clique_N, a monotone
#           function) against C(N,K) and 2^N; injectivity of the matching construction for N = 8.
#   lp    : threshold degree of K-Clique_N by an LP over S_N-invariant polynomials (numpy/scipy), feasible side verified
#           in exact integer arithmetic, infeasible side by an exact rational Farkas certificate when its support is unique.
#   sat   : SAT_n under encodeCNF (independent decoder): sizes, essential bits, Markov decrease, bounds on circuit size.
# Usage: python3 audit_r1109_r1113_thrdeg_sat.py cnf | lp | sat
import sys, itertools, math
from fractions import Fraction

def edges(N): return list(itertools.combinations(range(N), 2))

def has_clique(adj, N, K):
    for S in itertools.combinations(range(N), K):
        if all(adj[a] >> b & 1 for a, b in itertools.combinations(S, 2)): return True
    return False

def clique_table(N, K):
    E = edges(N); idx = {e: i for i, e in enumerate(E)}
    cm = [sum(1 << idx[e] for e in itertools.combinations(S, 2)) for S in itertools.combinations(range(N), K)]
    return E, cm

def mode_cnf():
    for N, K in [(4, 3), (5, 3), (6, 3), (5, 4), (6, 4), (7, 3)]:
        E, cm = clique_table(N, K); M = len(E)
        if N <= 6:
            free = bytearray(1 << M)
            for g in range(1 << M):
                free[g] = all(g & c != c for c in cm)
            cnt = sum(1 for g in range(1 << M) if free[g] and all(g >> i & 1 or not free[g | 1 << i] for i in range(M)))
        else:  # backtracking over edges, K-free graphs only, then maximality test
            cnt = 0; stack = [(0, 0)]
            while stack:
                g, i = stack.pop()
                if i == M:
                    if all(g >> j & 1 or any((g | 1 << j) & c == c for c in cm) for j in range(M)): cnt += 1
                    continue
                stack.append((g, i + 1))
                h = g | 1 << i
                if all(h & c != c for c in cm): stack.append((h, i + 1))
        print(f"N={N} K={K}: maximal K-clique-free graphs (= min CNF size of K-Clique) = {cnt}; C(N,K) = {math.comb(N, K)}; 2^N = {2**N}")
    # matching construction, N = 8: X = {0..3} with matching 01, 23; Y = {4..7}; each y picks one endpoint per matching edge
    N = 8; E, cm = clique_table(N, 3); idx = {e: i for i, e in enumerate(E)}; seen = set()
    for ch in itertools.product(range(2), repeat=8):
        g = 1 << idx[(0, 1)] | 1 << idx[(2, 3)]
        for yi, y in enumerate(range(4, 8)):
            g |= 1 << idx[(0 + ch[2 * yi], y)] | 1 << idx[(2 + ch[2 * yi + 1], y)]
        assert all(g & c != c for c in cm)
        for j in range(len(E)):  # greedy maximal extension
            if not g >> j & 1 and all((g | 1 << j) & c != c for c in cm): g |= 1 << j
        seen.add(g)
    print(f"N=8 matching construction: {len(seen)} distinct maximal triangle-free extensions of 256 graphs (2^(N^2/8) = 256)")

def mode_lp():
    import numpy as np
    from scipy.optimize import linprog
    for N, K in [(4, 3), (5, 3), (5, 4), (6, 3), (6, 4), (6, 5)]:
        E, cm = clique_table(N, K); M = len(E); idx = {e: i for i, e in enumerate(E)}
        G = np.arange(1 << M, dtype=np.int64); canon = G.copy()
        for p in itertools.permutations(range(N)):
            im = np.zeros_like(G)
            for (a, b), i in idx.items():
                j = idx[tuple(sorted((p[a], p[b])))]
                im |= ((G >> i) & 1) << j
            canon = np.minimum(canon, im)
        reps = sorted(set(canon.tolist()))
        f = {r: any(r & c == c for c in cm) for r in reps}
        pc = [bin(r).count("1") for r in reps]
        cano = canon.tolist()
        def feats(d):
            cols = [h for h, k in zip(reps, pc) if k <= d]; ci = {h: i for i, h in enumerate(cols)}
            A = [[0] * len(cols) for _ in reps]
            for ri, r in enumerate(reps):
                s = r
                while True:  # all subsets s of r
                    if bin(s).count("1") <= d: A[ri][ci[cano[s]]] += 1
                    if s == 0: break
                    s = (s - 1) & r
            return A
        res = None
        for d in range(1, math.comb(K, 2) + 1):
            A = feats(d); y = [1 if f[r] else -1 for r in reps]
            Ay = np.array([[-y[i] * v for v in row] for i, row in enumerate(A)], dtype=float)
            r_ = linprog(np.zeros(Ay.shape[1]), A_ub=Ay, b_ub=-np.ones(len(reps)), bounds=[(None, None)] * Ay.shape[1], method="highs")
            if r_.status == 0:
                # exact verification of a rationalised solution
                w = [Fraction(float(v)).limit_denominator(10**6) for v in r_.x]
                ok = all(y[i] * sum(a * b for a, b in zip(row, w)) > 0 for i, row in enumerate(A))
                res = (d, ok); break
            else:
                # Farkas: lambda >= 0, sum = 1, sum lambda_i y_i A_i = 0
                B = np.array([[y[i] * v for v in row] for i, row in enumerate(A)], dtype=float).T
                r2 = linprog(np.zeros(len(reps)), A_eq=np.vstack([B, np.ones(len(reps))]), b_eq=np.append(np.zeros(B.shape[0]), 1.0), bounds=[(0, None)] * len(reps), method="highs-ds")
                cert = "none"
                if r2.status == 0:
                    sup = [i for i, v in enumerate(r2.x) if v > 1e-9]
                    lam = [Fraction(float(r2.x[i])).limit_denominator(10**4) for i in sup]
                    z = all(sum(l * y[i] * A[i][c] for l, i in zip(lam, sup)) == 0 for c in range(len(A[0])))
                    cert = f"exact Farkas certificate on {len(sup)} graph classes: {'verified' if z and all(l > 0 for l in lam) else 'NOT verified exactly'}"
                print(f"  N={N} K={K}: degree {d} infeasible ({len(reps)} classes, {len(A[0])} invariants); {cert}")
        print(f"N={N} K={K}: thrdeg = {res[0]} (sign representation verified exactly: {res[1]})")

def decode(bits):
    # independent decoder written from the description in the proof file: pairs (1,d) digit; (0,1) end of literal;
    # (0,0) end of clause; literal = polarity digit then index digits, least significant first, last index digit 1.
    if len(bits) % 2: return None
    cnf, clause, cur = [], [], []
    for i in range(0, len(bits), 2):
        a, b = bits[i], bits[i + 1]
        if a: cur.append(b)
        elif b:
            if not cur: return None
            if len(cur) > 1 and cur[-1] != 1: return None
            clause.append((int("".join(map(str, reversed(cur[1:]))) or "0", 2), cur[0])); cur = []
        else:
            if cur: return None
            cnf.append(clause); clause = []
    if cur or clause: return None
    return cnf

def sat(cnf):
    vs = sorted({v for c in cnf for v, _ in c})
    return any(all(any(dict(zip(vs, a))[v] == p for v, p in c) for c in cnf) for a in itertools.product((0, 1), repeat=len(vs)))

def mode_sat():
    for n in (2, 4, 6, 8, 10, 12, 14):
        tt = {}
        for x in itertools.product((0, 1), repeat=n):
            c = decode(x); tt[x] = int(c is not None and sat(c))
        ones = [x for x in tt if tt[x]]
        ess = [i for i in range(n) if any(tt[x] != tt[x[:i] + (1 - x[i],) + x[i + 1:]] for x in tt)]
        # Markov decrease: max number of 1 -> 0 steps along an increasing chain
        dec = {}
        for x in sorted(tt, key=sum):
            best = 0
            for i in range(n):
                if x[i]:
                    yv = x[:i] + (0,) + x[i + 1:]
                    best = max(best, dec[yv] + (1 if tt[yv] == 1 and tt[x] == 0 else 0))
            dec[x] = best
        d = max(dec.values()); nots = (d).bit_length()  # ceil(log2(d+1))
        lb = (max(len(ess) - 1, 0) + nots) if ess else 0
        print(f"n={n}: |SAT_n| = {len(ones)}, essential bits = {len(ess)}, decrease = {d}, lower bound (essential-1) + ceil(log2(decrease+1)) = {lb}")
        if n == 10:
            g = lambda x: x[0] & x[4] & x[7] & ((x[2] & x[5]) | ((1 - x[2]) & x[3])) & (1 - (x[6] | x[8] | x[9]))
            assert all(g(x) == tt[x] for x in tt)
            print("   n=10: formula x0 x4 x7 ((x2 x5) or (not x2) x3) not(x6 or x8 or x9) verified: 11 gates (9 binary, 2 NOT)")
        if n == 6:
            g = lambda x: x[0] & x[3] & (1 - (x[2] | x[4] | x[5])); assert all(g(x) == tt[x] for x in tt)
            print("   n=6: formula x0 x3 not(x2 or x4 or x5) verified: 5 gates")
        if n == 8:
            g = lambda x: x[0] & x[2] & x[3] & x[5] & (1 - (x[4] | x[6] | x[7])); assert all(g(x) == tt[x] for x in tt)
            print("   n=8: formula x0 x2 x3 x5 not(x4 or x6 or x7) verified: 7 gates")

if __name__ == "__main__":
    {"cnf": mode_cnf, "lp": mode_lp, "sat": mode_sat}[sys.argv[1]]()
