#!/usr/bin/env python3
"""Second AI audit, run 343 (2026-12-21), pass 2 of row 26c-5r: proofs/STATUS_ROUTE_B_CLAUDE.md lines 1 to 195.
Angle: pass 1 rederived the normal form F096 and R150 by hand and tested only the dump patterns.  Here F096 and R150
are tested on ACTUAL restrictions (A, B, C) of tight degree-2 supports to <r>, found by random search over F_2 and F_3,
with d = r + 1 a-groups (codimension one), r = 2, 3.  The two d = 4 supports of rounds 774 and 777 are checked
(tight, degree 2, nu_ind, Q >= 3 over F_2 by audits/scripts/audit_subrank_decide.c).
Standard library + gcc.  Run: python3 audits/scripts/audit_routeB_r770_779_pass2.py
"""
import itertools, os, random, subprocess
random.seed(3430)

def random_tight_deg2(dims, lab):
    while True:
        labs = [random.sample(range(-lab, lab + 1), n) for n in dims]
        Z0 = [(i,j,k) for i in range(dims[0]) for j in range(dims[1]) for k in range(dims[2])
              if labs[0][i] + labs[1][j] + labs[2][k] == 0]
        random.shuffle(Z0); Z = []
        for c in Z0:
            if all(sum(1 for z in Z if z[f] == c[f]) < 2 for f in range(3)): Z.append(c)
        if len(set(c[0] for c in Z)) == dims[0] and len(Z) >= dims[0] + 1: return sorted(Z)

def rank_mod(rows, p):
    rows = [list(r) for r in rows]; rk = 0
    ncol = len(rows[0]) if rows else 0
    for c in range(ncol):
        piv = next((i for i in range(rk, len(rows)) if rows[i][c] % p), None)
        if piv is None: continue
        rows[rk], rows[piv] = rows[piv], rows[rk]
        inv = pow(rows[rk][c], p - 2, p)
        rows[rk] = [x * inv % p for x in rows[rk]]
        for i in range(len(rows)):
            if i != rk and rows[i][c] % p:
                f = rows[i][c]; rows[i] = [(a - f * b) % p for a, b in zip(rows[i], rows[rk])]
        rk += 1
    return rk

def inverse(Mx, p):
    n = len(Mx); aug = [list(Mx[i]) + [int(i == j) for j in range(n)] for i in range(n)]
    for c in range(n):
        piv = next((i for i in range(c, n) if aug[i][c] % p), None)
        if piv is None: return None
        aug[c], aug[piv] = aug[piv], aug[c]
        inv = pow(aug[c][c], p - 2, p); aug[c] = [x * inv % p for x in aug[c]]
        for i in range(n):
            if i != c and aug[i][c] % p:
                f = aug[i][c]; aug[i] = [(a - f * b) % p for a, b in zip(aug[i], aug[c])]
    return [row[n:] for row in aug]

def test(p, r, dims, nsupp, ntries, stats):
    d = r + 1
    assert dims[0] == d
    for _ in range(nsupp):
        Z = random_tight_deg2(dims, 5)
        w = {z: (1 if p == 2 else random.choice([1, 2])) for z in Z}
        for _ in range(ntries):
            B = [[random.randrange(p) for _ in range(dims[1])] for _ in range(r)]     # B[l][beta]
            C = [[random.randrange(p) for _ in range(dims[2])] for _ in range(r)]
            # group matrices M_g[i][j] = sum over cells (g, beta, gamma) of w * B[i][beta] * C[j][gamma]
            M = [[[sum(w[z] * B[i][z[1]] * C[j][z[2]] for z in Z if z[0] == g) % p for j in range(r)] for i in range(r)] for g in range(d)]
            vecM = [[M[g][i][j] for i in range(r) for j in range(r)] for g in range(d)]
            # all rows x in F^d with sum_g x_g M_g = E_ll
            sols = [[] for _ in range(r)]
            for x in itertools.product(range(p), repeat=d):
                comb = [sum(x[g] * vecM[g][e] for g in range(d)) % p for e in range(r * r)]
                nz = [e for e in range(r * r) if comb[e]]
                if len(nz) == 1 and comb[nz[0]] == 1 and nz[0] % (r + 1) == 0:
                    sols[nz[0] // (r + 1)].append(x)
            if not all(sols): continue
            stats["restr"] += 1
            dep = rank_mod(vecM, p) < d
            # R150 with both alternatives, over all A with this (B, C)
            exists_zero_col = any(all(any(x[q] == 0 for x in sols[l]) for l in range(r)) for q in range(d))
            for A in itertools.islice(itertools.product(*sols), 20):      # A[l] = row l (length d); columns a_g
                stats["A"] += 1
                zero_col = any(all(A[l][g] == 0 for l in range(r)) for g in range(d))
                # the image really is <r>
                img_ok = all(sum(A[l][g] * M[g][i][j] for g in range(d)) % p == int(l == i == j)
                             for l in range(r) for i in range(r) for j in range(r))
                assert img_ok
                if exists_zero_col != (zero_col or dep): stats["R150_bad"] += 1
                if (zero_col or dep): stats["R150_pos"] += 1
                if dep and not zero_col: stats["dep_only"] += 1
                if zero_col and not dep: stats["zero_only"] += 1
                # F096 for every q with A_R invertible
                for q in range(d):
                    R = [g for g in range(d) if g != q]
                    AR = [[A[l][g] for g in R] for l in range(r)]             # columns a_g, g in R
                    inv = inverse(AR, p)
                    if inv is None: continue
                    # a_q = sum_{g in R} N_g a_g  =>  N = AR^{-1} a_q
                    N = [sum(inv[t][l] * A[l][q] for l in range(r)) % p for t in range(r)]
                    ok = True; Dvec = []
                    for t, g in enumerate(R):
                        D = [[(M[g][i][j] + N[t] * M[q][i][j]) % p for j in range(r)] for i in range(r)]
                        want = [[(inv[t][i] if i == j else 0) for j in range(r)] for i in range(r)]
                        ok &= (D == want); Dvec.append([D[i][i] for i in range(r)])
                        if N[t] == 0: ok &= all(M[g][i][j] == 0 for i in range(r) for j in range(r) if i != j)
                    ok &= rank_mod(Dvec, p) == r
                    stats["F096"] += 1; stats["F096_bad"] += (not ok)
                    stats["K_hist"][sum(1 for x in N if x)] = stats["K_hist"].get(sum(1 for x in N if x), 0) + 1

for p, r, dims, nsupp, ntries in [(2, 2, (3,3,3), 60, 300), (2, 2, (3,4,4), 60, 300), (3, 2, (3,3,3), 40, 300),
                                  (3, 2, (3,4,3), 30, 300), (2, 3, (4,4,4), 60, 3000), (2, 3, (4,5,4), 30, 3000), (3, 3, (4,4,4), 15, 6000)]:
    st = dict(restr=0, A=0, R150_bad=0, R150_pos=0, dep_only=0, zero_only=0, F096=0, F096_bad=0, K_hist={})
    test(p, r, dims, nsupp, ntries, st)
    print("F_%d r=%d dims=%s: %d pairs (B,C) admitting a restriction, %d matrices A; R150 (zero column for some A' iff A has one or the M_g are dependent): %d failures, positive in %d (dependent only %d, zero column with independent M_g %d); F096: %d normal forms (A, q), %d failures, |K| histogram %s"
          % (p, r, dims, st["restr"], st["A"], st["R150_bad"], st["R150_pos"], st["dep_only"], st["zero_only"], st["F096"], st["F096_bad"], dict(sorted(st["K_hist"].items()))), flush=True)

# the two d = 4 supports of rounds 774 and 777
HERE = os.path.dirname(os.path.abspath(__file__))
EXE = os.path.join(os.environ.get("TMPDIR", "/tmp"), "audit_subrank_decide")
subprocess.check_call(["gcc", "-O2", "-o", EXE, os.path.join(HERE, "audit_subrank_decide.c")])
def nu_ind(Z):
    Z = list(Z); S = set(Z); best = 0
    for size in range(1, len(Z) + 1):
        ok = False
        for I in itertools.combinations(Z, size):
            if any(len(set(c[f] for c in I)) < size for f in range(3)): continue
            box = [set(c[f] for c in I) for f in range(3)]
            if any(all(z[f] in box[f] for f in range(3)) for z in S - set(I)): continue
            ok = True; break
        if not ok: break
        best = size
    return best
def tight(Z, n=4, lab=4):
    # injective integer labels with a_i + b_j + c_k = 0 on Z: small exhaustive search, a_0 = 0
    for a in itertools.permutations(range(-lab, lab + 1), n):
        if a[0] != 0: continue
        for b in itertools.permutations(range(-lab, lab + 1), n):
            c = {}
            ok = True
            for (i, j, k) in Z:
                v = -a[i] - b[j]
                if c.setdefault(k, v) != v: ok = False; break
            if ok and len(set(c.values())) == len(c): return (a, b, tuple(c[k] for k in sorted(c)))
    return None
for name, Z in [("round 774 (dump 0)", [(0,1,3),(0,3,0),(1,2,3),(1,0,0),(2,3,1),(2,0,2),(3,2,2),(3,1,1)]),
                ("round 777 / 779", [(0,0,2),(0,3,1),(1,1,1),(1,2,0),(2,2,3),(2,1,2),(3,3,0),(3,0,3)])]:
    deg = max(sum(1 for z in Z if z[f] == v) for f in range(3) for v in range(4))
    ent = [str(int((i,j,k) in Z)) for i in range(4) for j in range(4) for k in range(4)]
    out = subprocess.run([EXE], input="2 4 4 4 3 " + " ".join(ent) + "\n", capture_output=True, text=True).stdout.split()
    print("support of %s: max value degree %d ; tight labels %s ; nu_ind = %d ; Q >= 3 over F_2: %s" % (name, deg, tight(Z), nu_ind(Z), out))
