#!/usr/bin/env python3
"""Second AI audit, run 334 (pass 2 of row 26c-21ai): proofs/SLICE_STRENGTH_FQ_CLAUDE.md rounds 757 to 768.
Independent of audit_slice_strength_fq_r757_768.py (run 178): no search over GL x GL, no commutation test.

p1 P R [SAMPLE]: pivot criterion of round 761 (auditor's corrected form of run 178), over F_P, size R, k = 0.
    For every R x R matrix X (or SAMPLE random ones) the slice space V = <E_ll (l != k), X> is tested for
    equivalence with the diagonal matrices by the rank-one basis test: V = P Diag Q with P, Q invertible iff V
    contains R rank-one matrices u_i v_i^T with (u_i) independent and (v_i) independent. All elements of V are
    enumerated. Compared with: X[k][k] != 0 and X[m][m'] X[k][k] = X[m][k] X[k][m'] for all m != m' outside k.
    The case X[k][k] = 0 (not covered by run 178) is included: claim of run 334 is 'never equivalent'.
p2 P: remark of round 761 on the spurious pattern: b_1 c_1^T + b_2 c_2^T = E_11 on rows {0,1} x columns {1,2}
    with b_i of full support on {0,1} and c_i of full support on {1,2}: number of solutions over F_P (claim 0).
Usage: python3 audit_r761_r766_pivot_sylvester_pass2.py p1 2 4 | p1 3 3 | p1 5 3 20000 | p2 7"""
import itertools, random, sys

def rank(rows, p):
    M = [list(r) for r in rows]; rk = 0
    for c in range(len(M[0]) if M else 0):
        piv = next((i for i in range(rk, len(M)) if M[i][c] % p), None)
        if piv is None: continue
        M[rk], M[piv] = M[piv], M[rk]; inv = pow(M[rk][c], p - 2, p)
        M[rk] = [x * inv % p for x in M[rk]]
        for i in range(len(M)):
            if i != rk and M[i][c] % p:
                f = M[i][c]; M[i] = [(x - f * y) % p for x, y in zip(M[i], M[rk])]
        rk += 1
    return rk

def rank_one_factors(M, p, r):
    """M of rank one: return (u, v) with M = u v^T, v normalized by the first nonzero row of M."""
    i0 = next(i for i in range(r) if any(M[i]))
    v = M[i0]; j0 = next(j for j in range(r) if v[j]); inv = pow(v[j0], p - 2, p)
    u = tuple(M[i][j0] * inv % p for i in range(r))
    return u, tuple(v)

def full(X, p, r, k=0):
    others = [l for l in range(r) if l != k]
    ones = {}
    for coef in itertools.product(range(p), repeat=r):
        # coef[0] multiplies X, coef[1:] multiply E_ll; normalize projectively: first nonzero coefficient 1
        nz = next((c for c in coef if c), None)
        if nz != 1: continue
        M = [[coef[0] * X[i][j] % p for j in range(r)] for i in range(r)]
        for c, l in zip(coef[1:], others): M[l][l] = (M[l][l] + c) % p
        if rank(M, p) == 1:
            ones[coef] = rank_one_factors(M, p, r)
    L = list(ones.values())
    if len(L) < r: return False, len(L)
    for sub in itertools.combinations(L, r):
        if rank([u for u, v in sub], p) == r and rank([v for u, v in sub], p) == r: return True, len(L)
    return False, len(L)

def crit(X, p, r, k=0):
    if X[k][k] % p == 0: return False
    o = [m for m in range(r) if m != k]
    return all((X[m][m2] * X[k][k] - X[m][k] * X[k][m2]) % p == 0 for m in o for m2 in o if m != m2)

def p1(p, r, sample=None):
    random.seed(334)
    if sample is None: gen = (tuple(tuple(v[r * i:r * i + r]) for i in range(r)) for v in itertools.product(range(p), repeat=r * r))
    else: gen = (tuple(tuple(random.randrange(p) for _ in range(r)) for _ in range(r)) for _ in range(sample))
    n = nfull = agree = n0 = full0 = maxones = 0; hyp = hypfull = 0; bad = None
    for X in gen:
        f, cnt = full(X, p, r); c = crit(X, p, r); n += 1; nfull += f; agree += (f == c); maxones = max(maxones, cnt if f else 0)
        if X[0][0] == 0: n0 += 1; full0 += f
        # hypothesis of the original sentence: X[k][k] != 0, no nonzero off-diagonal entry outside row and column k
        if X[0][0] and all(X[i][j] == 0 for i in range(1, r) for j in range(1, r) if i != j):
            hyp += 1; hypfull += f
        if f != c and bad is None: bad = X
    print('F_%d, r = %d: X tested %d; equivalent to <r>: %d; agreement with the criterion: %d of %d; first disagreement: %s' % (p, r, n, nfull, agree, n, bad))
    print('   X[k][k] = 0: %d, of them equivalent to <r>: %d;   original hypothesis of round 761: %d, of them equivalent: %d (false: %d);   rank-one points in a full space: %d' % (n0, full0, hyp, hypfull, hyp - hypfull, maxones))

def p2(p):
    nz = range(1, p); sol = 0; tot = 0
    for b1 in itertools.product(nz, repeat=2):
        for c1 in itertools.product(nz, repeat=2):
            for b2 in itertools.product(nz, repeat=2):
                for c2 in itertools.product(nz, repeat=2):
                    tot += 1
                    # rows 0,1 ; columns 1,2 ; target E_11 has its 1 at (row 1, column 1) = local (1, 0)
                    M = [[(b1[i] * c1[j] + b2[i] * c2[j]) % p for j in range(2)] for i in range(2)]
                    if M == [[0, 0], [1, 0]]: sol += 1
    print('F_%d: full-support tuples %d, solutions %d' % (p, tot, sol))

if __name__ == '__main__':
    if sys.argv[1] == 'p1': p1(int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]) if len(sys.argv) > 4 else None)
    else: p2(int(sys.argv[2]))
