#!/usr/bin/env python3
"""Second AI audit, run 348 (2026-12-21), pass 2 of proofs/STATUS_ROUTE_B_CLAUDE.md rounds 957 to 1073.
Spot checks of log statements that pass 1 (run 189) did not test.  Standard library plus the exact decider.

Usage (repository root):
    gcc -O2 -o /tmp/dec audits/scripts/audit_subrank_decide.c
    python3 -u audits/scripts/audit_routeB_r957_1073_pass2.py /tmp/dec

(a) round 991 (R8 of the fourth referee pass): the tensor sum_{uv in E} e_u (x) e_v (x) e_u of a bipartite graph has
    subrank equal to the rank of the biadjacency matrix.  Exact Q over F_2 and F_3 against Gaussian elimination.
(b) round 958: even cube {000, 011, 101, 110} with coefficients: Q = 2 iff char != 2 and the product of the four
    coefficients is a nonzero square; includes the tensor of Q(sqrt 2) of round 991 reduced mod 3 (product 2).
(c) round 994: on the triangle graph tensor (= W) the bound of R229 at p = 3 is 2 > nu = 1 = Q.
(d) round 991 (C991): Cayley hyperdeterminant of the multiplication tensor of Q(sqrt 2) is 8, positive, not a
    rational square.
"""
import itertools, random, subprocess, sys
dec = sys.argv[1]
def run(records):
    out = subprocess.run([dec], input="".join(records), capture_output=True, text=True).stdout.split()
    assert len(out) == len(records), (len(out), len(records))
    return [int(x) for x in out]
def rec(p, dims, r, cells):
    n1, n2, n3 = dims
    T = [[[0]*n3 for _ in range(n2)] for _ in range(n1)]
    for (i, j, k), c in cells.items(): T[i][j][k] = c % p
    return "%d %d %d %d %d " % (p, n1, n2, n3, r) + " ".join(
        str(T[i][j][k]) for i in range(n1) for j in range(n2) for k in range(n3)) + "\n"
def rank_mod(M, p):
    M = [row[:] for row in M]; rk = 0
    for c in range(len(M[0])):
        piv = next((i for i in range(rk, len(M)) if M[i][c] % p), None)
        if piv is None: continue
        M[rk], M[piv] = M[piv], M[rk]; inv = pow(M[rk][c], p - 2, p)
        M[rk] = [(x * inv) % p for x in M[rk]]
        for i in range(len(M)):
            if i != rk and M[i][c] % p:
                f = M[i][c]; M[i] = [(x - f * y) % p for x, y in zip(M[i], M[rk])]
        rk += 1
    return rk

# (a)
rng = random.Random(3481)
for p, nu, nv, nsamp, coefs in ((2, 3, 3, 200, (1,)), (2, 4, 4, 40, (1,)), (2, 3, 5, 40, (1,)), (3, 3, 3, 40, (1, 2))):
    recs = []; want = []; hist = {}
    for _ in range(nsamp):
        M = [[rng.choice((0,) + coefs) if rng.random() < 0.6 else 0 for _ in range(nv)] for _ in range(nu)]
        rk = rank_mod(M, p); hist[rk] = hist.get(rk, 0) + 1
        cells = {(u, v, u): M[u][v] for u in range(nu) for v in range(nv) if M[u][v]}
        for r in (1, 2, 3):
            if r > min(nu, nv): continue
            recs.append(rec(p, (nu, nv, nu), r, cells)); want.append(int(rk >= r))
    got = run(recs)
    print("(a) F_%d, %d x %d biadjacency matrices (entries in %s): %d matrices, rank histogram %s, decisions %d, "
          "mismatches of [Q >= r] against [rank >= r]: %d" % (p, nu, nv, (0,) + coefs, nsamp, dict(sorted(hist.items())),
          len(recs), sum(a != b for a, b in zip(got, want))), flush=True)
# rank 4 cannot be seen by the decider (r <= 3): at 4 x 4 the test only separates ranks 0..3 from each other and >= 3.

# (b)
even = [(0, 0, 0), (0, 1, 1), (1, 0, 1), (1, 1, 0)]
recs = []; info = []
for p in (2, 3):
    for co in itertools.product(range(1, p), repeat=4):
        prod = 1
        for c in co: prod = prod * c % p
        square = p != 2 and any(x * x % p == prod for x in range(1, p))
        recs.append(rec(p, (2, 2, 2), 2, dict(zip(even, co)))); info.append((p, co, prod, square))
got = run(recs)
bad = 0
for g, (p, co, prod, square) in zip(got, info):
    bad += g != int(square)
print("(b) even cube: %d coefficient patterns over F_2, F_3; Q >= 2 exactly when char != 2 and the product is a "
      "nonzero square: mismatches %d; pattern (1,1,1,2) over F_3 (the tensor of Q(sqrt 2) mod 3): Q >= 2 is %d"
      % (len(recs), bad, got[[i for i, x in enumerate(info) if x[0] == 3 and x[1] == (1, 1, 1, 2)][0]]))

# (c) triangle with vertices a, b, c of colours 1, 2, 3; parts: {a, e_bc}, {b, e_ac}, {c, e_ab}
tri = [(0, 0, 1), (1, 0, 0), (0, 1, 0)]            # edges ab, bc, ac
def nu(cells):
    best = 0
    for k in range(1, len(cells) + 1):
        for S in itertools.combinations(cells, k):
            if all(len({s[f] for s in S}) == k for f in range(3)): best = k
    return best
def nu_p(cells, p, f):
    """largest set of cells pairwise distinct in the two coordinates other than f, every value of f used <= p - 1 times"""
    best = 0; others = [g for g in range(3) if g != f]
    for k in range(1, len(cells) + 1):
        for S in itertools.combinations(cells, k):
            if all(len({s[g] for s in S}) == k for g in others) and \
               all(sum(1 for s in S if s[f] == v) <= p - 1 for v in {s[f] for s in S}): best = k
    return best
q = run([rec(3, (2, 2, 2), r, {c: 1 for c in tri}) for r in (1, 2)])
print("(c) triangle graph tensor: nu =", nu(tri), "| nu^(3)_f for f = 1, 2, 3:", [nu_p(tri, 3, f) for f in range(3)],
      "| nu^(2)_f:", [nu_p(tri, 2, f) for f in range(3)], "| over F_3: Q >= 1:", q[0], "Q >= 2:", q[1])

# (d)
def hyperdet(a):
    g = lambda i, j, k: a.get((i, j, k), 0)
    s2 = sum(g(*x) ** 2 * g(*[1 - t for t in x]) ** 2 for x in ((0,0,0), (0,0,1), (0,1,0), (1,0,0)))
    s1 = (g(0,0,0)*g(0,0,1)*g(1,1,0)*g(1,1,1) + g(0,0,0)*g(0,1,0)*g(1,0,1)*g(1,1,1) + g(0,0,0)*g(1,0,0)*g(0,1,1)*g(1,1,1)
          + g(0,0,1)*g(0,1,0)*g(1,0,1)*g(1,1,0) + g(0,0,1)*g(1,0,0)*g(0,1,1)*g(1,1,0) + g(0,1,0)*g(1,0,0)*g(0,1,1)*g(1,0,1))
    s4 = g(0,0,0)*g(0,1,1)*g(1,0,1)*g(1,1,0) + g(0,0,1)*g(0,1,0)*g(1,0,0)*g(1,1,1)
    return s2 - 2 * s1 + 4 * s4
# Q(sqrt 2) in the basis 1, s: T[i][j][k] = coefficient of basis element k in (basis i)(basis j)
T = {(0, 0, 0): 1, (0, 1, 1): 1, (1, 0, 1): 1, (1, 1, 0): 2}
assert hyperdet({(0, 0, 0): 1, (1, 1, 1): 1}) == 1                      # <2>
assert hyperdet({(0, 0, 1): 1, (0, 1, 0): 1, (1, 0, 0): 1}) == 0        # W
print("(d) hyperdeterminant of the multiplication tensor of Q(sqrt 2):", hyperdet(T))
