# Audit run 187: independent checks for rounds 816 to 829 of proofs/STATUS_ROUTE_B_CLAUDE.md
# (F106, F108, round 822 counts for the one-clause gadget, slice cover number). Standard library only.
import itertools, sys

# ---------- T1: F106, image version of W_1 at r = 2 over F_p ----------
def t1(p):
    idx = list(itertools.product(range(2), repeat=3))
    def tens(f): return tuple(f(i, j, k) % p for (i, j, k) in idx)
    U = tens(lambda i, j, k: 1 if i == j == k else 0)
    vecs = [v for v in itertools.product(range(p), repeat=2) if any(v)]
    mats = [m for m in itertools.product(range(p), repeat=4)]
    S = set()
    for a in vecs:
        for M in mats:
            S.add(tens(lambda i, j, k: a[i] * M[2 * j + k]))
            S.add(tens(lambda i, j, k: a[j] * M[2 * i + k]))
            S.add(tens(lambda i, j, k: a[k] * M[2 * i + j]))
    S = sorted(S)                       # contains 0 (M = 0)
    inv = [m for m in mats if (m[0] * m[3] - m[1] * m[2]) % p]
    orbit = set()
    for A in inv:
        for B in inv:
            for C in inv:
                # image of <2>: sum_a A[i][a] B[j][a] C[k][a]
                orbit.add(tens(lambda i, j, k: A[2 * i] * B[2 * j] * C[2 * k] + A[2 * i + 1] * B[2 * j + 1] * C[2 * k + 1]))
    Sset = set(S)
    sub = lambda X, Y: tuple((x - y) % p for x, y in zip(X, Y))
    tot = bad = 0; ordered = 0; ordbad = 0; first = None; multi = set(); multibad = set()
    for a, Y1 in enumerate(S):
        R = sub(U, Y1)
        for b, Y2 in enumerate(S):
            Y3 = sub(R, Y2)
            if Y3 not in Sset: continue
            red = any(sub(U, Y) in orbit for Y in (Y1, Y2, Y3))
            ordered += 1; ordbad += (not red)
            multi.add(tuple(sorted((Y1, Y2, Y3))))
            if not red: multibad.add(tuple(sorted((Y1, Y2, Y3))))
            if b >= a:
                tot += 1
                if not red:
                    bad += 1
                    if first is None: first = (Y1, Y2, Y3)
    print('T1 p = %d: slice rank <= 1 tensors %d, orbit of <2> %d; pairs Y1 <= Y2 with Y3 of slice rank <= 1: %d, without a redundant term: %d; ordered pairs %d, bad %d; multisets {Y1, Y2, Y3}: %d, bad %d'
          % (p, len(S), len(orbit), tot, bad, ordered, ordbad, len(multi), len(multibad)))
    return first, orbit, U, sub

first, orbit, U, sub = t1(2)
print('   first bad decomposition over F_2 (entries in the order 000,001,010,011,100,101,110,111):', first)
print('   <2> - Y_s in the orbit of <2>:', [sub(U, Y) in orbit for Y in first])
if len(sys.argv) > 1: t1(3)

# ---------- induced matchings by brute force ----------
def is_ind(M, Z):
    for f in range(3):
        if len({c[f] for c in M}) < len(M): return False
    I = [{c[f] for c in M} for f in range(3)]
    Ms = set(M)
    return not any(c not in Ms and all(c[f] in I[f] for f in range(3)) for c in Z)
def nu_ind(Z):
    Z = list(Z)
    for s in range(len(Z), 0, -1):
        for M in itertools.combinations(Z, s):
            if is_ind(M, Z): return s
    return 0

# ---------- T2: F108 ----------
X = [('a', 'y', 's'), ('b', 'w', 'r'), ('b', 'y', 't'), ('c', 'u', 't'), ('c', 'w', 'v')]
Xp = [(0, 0, 0), (1, 1, 1), (1, 0, 2), (2, 2, 2), (2, 3, 3)]
print('T2 nu_ind(X) =', nu_ind(X), ' nu_ind(X\') =', nu_ind(Xp), ' {z, c4, c7} induced in X\':', is_ind([Xp[0], Xp[1], Xp[4]], Xp))

# ---------- T3: one-clause gadget (cells of CLAUSE_GADGET_CLAUDE.md), round 822 ----------
c = {0: ('p0', 'e0', 'e3'), 1: ('e12', 'e0', 'e1'), 2: ('e2', 'p2', 'e1'), 3: ('e2', 'p3', 'e3'),
     4: ('e4', 'e7', 'p4'), 5: ('e4', 'e13', 'e5'), 6: ('e6', 'p6', 'e5'), 7: ('e6', 'e7', 'p7'),
     8: ('e8', 'e11', 'p8'), 9: ('e8', 'e9', 'e14'), 10: ('e10', 'e9', 'p10'), 11: ('e10', 'e11', 'p11'),
     12: ('e12', 'e13', 'e14')}
Z = list(c.values())
print('T3 gadget: cells', len(Z), 'nu_ind', nu_ind(Z))
# cell graph, maximum matching by brute force, slice cover number by brute force
slices = {}
for i, x in c.items():
    for f in range(3): slices.setdefault((f, x[f]), set()).add(i)
assert max(len(s) for s in slices.values()) == 2
edges = [tuple(sorted(s)) for s in slices.values() if len(s) == 2]
mu = max(k for k in range(len(edges) + 1) for E in itertools.combinations(edges, k) if len({v for e in E for v in e}) == 2 * k)
SL = list(slices.values())
cover = next(k for k in range(1, 14) if any(set().union(*C) == set(c) for C in itertools.combinations(SL, k)))
print('   maximum matching of the cell graph', mu, ' n - mu =', len(Z) - mu, ' slice cover number (brute force)', cover)
def shared_leg(i, j): return next(f for f in range(3) if c[i][f] == c[j][f])
def decomps():
    cyc = [[0, 1, 2, 3], [4, 5, 6, 7], [8, 9, 10, 11]]
    for par in itertools.product(range(2), repeat=3):
        for leg in range(3):
            parts = []
            for k, idx in zip(par, cyc):
                for i in (k, k + 2):
                    a, b = idx[i % 4], idx[(i + 1) % 4]
                    parts.append((shared_leg(a, b), (a, b)))
            parts.append((leg, (12,)))
            yield parts
def full_ok(parts):
    for leg in range(3):
        P = [q for q in parts if q[0] == leg]
        if P and nu_ind([c[i] for _, ids in P for i in ids]) < len(P): return False
    return True
D = list(decomps())
C0 = sum(1 for P in D if not full_ok(P))
C1 = sum(1 for P in D if all(not full_ok(P[:j] + P[j + 1:]) for j in range(len(P))))
print('   structured decompositions', len(D), ' satisfying C_0:', C0, ' satisfying C_1:', C1)
# the decomposition of R200, Step 1: parity (cycle 0: {c0,c1},{c2,c3}; cycles 1, 2: leg-1 pairs), clause leg 1
R200 = [(1, (0, 1)), (0, (2, 3)), (0, (4, 5)), (0, (6, 7)), (0, (8, 9)), (0, (10, 11)), (0, (12,))]
print('   R200 decomposition: every leg part has a perfect induced matching:', full_ok(R200),
      ' (nu_ind of its leg-1 part = %d < 6 slices: C_0 holds for it, so Lemma F + R199 already exclude Q = 7; R200 Step 3 does it without Lemma F)' % nu_ind([c[i] for f, ids in R200 if f == 0 for i in ids]))
