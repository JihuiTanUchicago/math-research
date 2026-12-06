# Audit run 61: certificate that minimum DNF size is not multiplicative for AND on disjoint variables (F142 (i)).
# f on 4 variables, ones = {2,3,5,6,7,9,10,11,12,14} (bit i of z = variable i). dnf(f) = 5, dnf(f(u) AND f(w)) <= 24 < 25.
# Standard library only when run without arguments (verifies the stored cover); 'find' recomputes the cover with scipy.
import sys, itertools
n = 4; ONES = frozenset([2, 3, 5, 6, 7, 9, 10, 11, 12, 14])
cubes = [(m, s) for m in range(16) for s in range(16) if s & ~m == 0]
pts = lambda c: frozenset(z for z in range(16) if z & c[0] == c[1])
imps = [c for c in cubes if pts(c) <= ONES]
primes = [c for c in imps if not any(pts(c) < pts(d) for d in imps)]
def term(c, names): return "".join((names[i] if c[1] >> i & 1 else "~" + names[i]) for i in range(n) if c[0] >> i & 1) or "1"
print("prime implicants of f:", [term(c, "abcd") for c in primes])
tau = next(r for r in range(1, 11) if any(frozenset().union(*map(pts, S)) == ONES for S in itertools.combinations(imps, r)))
print("dnf(f) =", tau, "(exhaustive over all sets of implicants)")
if len(sys.argv) > 1 and sys.argv[1] == "find":
    import numpy as np
    from scipy.optimize import milp, LinearConstraint, Bounds
    P = [(a, b) for a in sorted(ONES) for b in sorted(ONES)]; ix = {p: i for i, p in enumerate(P)}
    S = [(c, d) for c in primes for d in primes]; A = np.zeros((len(P), len(S)))
    for j, (c, d) in enumerate(S):
        for a in pts(c):
            for b in pts(d): A[ix[(a, b)], j] = 1
    r = milp(np.ones(len(S)), constraints=LinearConstraint(A, 1, np.inf), integrality=np.ones(len(S)), bounds=Bounds(0, 1))
    print("milp status", r.status, "value", r.fun); print("COVER =", [S[j] for j in range(len(S)) if r.x[j] > .5])
    sys.exit()
COVER = [((3, 2), (10, 2)), ((3, 2), (13, 5)), ((3, 2), (13, 12)), ((6, 2), (6, 2)), ((6, 2), (13, 5)), ((6, 2), (13, 9)), ((6, 2), (13, 12)), ((10, 2), (3, 2)), ((10, 2), (13, 9)), ((13, 5), (3, 2)), ((13, 5), (10, 2)), ((13, 5), (13, 5)), ((13, 5), (13, 9)), ((13, 5), (13, 12)), ((13, 9), (3, 2)), ((13, 9), (6, 2)), ((13, 9), (13, 5)), ((13, 9), (13, 9)), ((13, 9), (13, 12)), ((13, 12), (3, 2)), ((13, 12), (10, 2)), ((13, 12), (13, 5)), ((13, 12), (13, 9)), ((13, 12), (13, 12))]
ok = all(pts(c) <= ONES and pts(d) <= ONES for c, d in COVER)
covered = set((a, b) for c, d in COVER for a in pts(c) for b in pts(d))
print(f"stored cover: {len(COVER)} terms, all implicants of f(u) AND f(w): {ok}, covers all {len(ONES) ** 2} ones: {covered == set((a, b) for a in ONES for b in ONES)}")
print("terms:", " + ".join(term(c, "abcd") + "." + term(d, "ABCD") for c, d in COVER))
print(f"hence dnf(f AND f') <= {len(COVER)} < {tau * tau} = dnf(f)^2")
