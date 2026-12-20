#!/usr/bin/env python3
"""Second AI audit, run 330 (pass 2 of rounds 714 to 729): the second sentence of the round 729 remark,
'With (B, C) fixed, block-fullness is reachable iff the group matrices span only r dimensions'.
Setting: (A, B, C) restricts T_Z (d a-groups) to <r>, r = Q(Z) < d, M_p = B T_p C^T.
  X := some r of the M_p span the diagonal space D_r   (<=> an r-subset of groups is full through (B, C))
  Y := span{M_p : all p} has dimension r               (the sentence of round 729)
Y => X always; X => Y is false.  t1: explicit example.  t2: random supports over F_2 with nb = r (so that
Q(Z) <= r and a valid A proves Q(Z) = r): counts of X, Y, and the brute-force meaning of X (some r-subset S
has A' with sum_{p in S} A'[i, p] M_p = E_ii, tested by solving the linear system).
Usage: python3 audit_r729_pass2.py"""
import itertools, random
def rank(vs):
    bas = {}; r = 0
    for x in vs:
        while x:
            h = x.bit_length() - 1
            if h in bas: x ^= bas[h]
            else: bas[h] = x; r += 1; break
    return r
def inspan(vs, t): return rank(vs) == rank(vs + [t])
def mats(Z, d, r, B, C):
    """M_p as r*r-bit masks; B[b], C[c] are r-bit column masks"""
    M = [0] * d
    for (p, b, c) in Z:
        for i in range(r):
            for j in range(r):
                if B[b] >> i & 1 and C[c] >> j & 1: M[p] ^= 1 << (i * r + j)
    return M
def analyse(Z, d, r, B, C):
    M = mats(Z, d, r, B, C); E = [1 << (i * r + i) for i in range(r)]
    if not all(inspan(M, e) for e in E): return None          # no valid A
    Y = rank(M) == r
    X = any(rank([M[p] for p in S]) == r and all(inspan([M[p] for p in S], e) for e in E) for S in itertools.combinations(range(d), r))
    return X, Y, M
# t1
Z = [(0, 0, 0), (1, 1, 1), (2, 0, 1)]; X, Y, M = analyse(Z, 3, 2, [1, 2], [1, 2])
print('t1: Z =', Z, 'B = C = I_2, r = 2 = number of b-values, so Q(Z) = 2 < d = 3')
print('    M_p (bits i*2+j):', M, ' dim span =', rank(M), ' X (groups 0, 1 full through (B, C)) =', X, ' Y =', Y)
# t2
rng = random.Random(330); cnt = dict(valid=0, X=0, Y=0, Y_not_X=0, X_not_Y=0)
while cnt['valid'] < 20000:
    d = rng.choice((3, 4)); r = rng.choice((2, 3))
    if r >= d: continue
    nb = r; nc = rng.randint(r, 5)
    Z = set()
    for p in range(d):
        for _ in range(rng.choice((1, 2))): Z.add((p, rng.randrange(nb), rng.randrange(nc)))
    Z = sorted(Z)
    B = [rng.randrange(1 << r) for _ in range(nb)]; C = [rng.randrange(1 << r) for _ in range(nc)]
    res = analyse(Z, d, r, B, C)
    if res is None: continue
    X, Y, _ = res; cnt['valid'] += 1; cnt['X'] += X; cnt['Y'] += Y; cnt['Y_not_X'] += (Y and not X); cnt['X_not_Y'] += (X and not Y)
print('t2:', cnt)
