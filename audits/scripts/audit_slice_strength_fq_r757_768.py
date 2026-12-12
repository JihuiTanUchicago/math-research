#!/usr/bin/env python3
"""Second AI audit, run 178 (second item): proofs/SLICE_STRENGTH_FQ_CLAUDE.md rounds 757 to 768 (codimension one).
t1: 'pivot' and 'extended pivot' of round 761 over F2, r = 3, k = 0, by brute force over GL_3(F2) x GL_3(F2):
    for every X with X[k][k] = 1 and no nonzero off-diagonal entry outside row and column k (64 matrices), is the
    tensor with slices E_11, E_22, X equivalent to <3> (the three slices P S Q^T simultaneously diagonal for some
    invertible P, Q)? Compared with the auditor's criterion X[m][k] X[k][m'] = 0 for all m != m' outside k.
    Also prints the rank of X and of E_kk - X (both must be <= 2 in the setting of the lemma).
t2: same over F3 by the commutation criterion (exact: the slice space is equivalent to the diagonal matrices iff
    for one, hence every, invertible element M0 of the space the matrices M0^{-1} S commute and are diagonalizable;
    here used in the form 'M0^{-1} E_11 and M0^{-1} E_22 commute'), for all 3^6 such X with X[k][k] = 1.
t3: Sylvester rule R174 over F2, r = 3: all (b_1, c_1, ..., b_4, c_4) with b_1 c_1^T + b_2 c_2^T + b_3 c_3^T +
    b_4 c_4^T = E_kk (2^24 tuples, enumerated as 2^18 triples and completion of the fourth term): rank B + rank C
    <= 5, and the pattern rule (on one side all vectors not supported in {k} have the same support outside k).
Usage: python3 audit_slice_strength_fq_r757_768.py t1 | t2 | t3"""
import itertools, sys

def mul(A, B, p): return tuple(tuple(sum(A[i][l] * B[l][j] for l in range(len(B))) % p for j in range(len(B[0]))) for i in range(len(A)))
def tr(A): return tuple(zip(*A))
def det3(A, p): return (A[0][0] * (A[1][1] * A[2][2] - A[1][2] * A[2][1]) - A[0][1] * (A[1][0] * A[2][2] - A[1][2] * A[2][0]) + A[0][2] * (A[1][0] * A[2][1] - A[1][1] * A[2][0])) % p
def rank(M, p):
    M = [list(r) for r in M]; rk = 0
    for c in range(len(M[0])):
        piv = next((i for i in range(rk, len(M)) if M[i][c] % p), None)
        if piv is None: continue
        M[rk], M[piv] = M[piv], M[rk]; inv = pow(M[rk][c], p - 2, p)
        M[rk] = [x * inv % p for x in M[rk]]
        for i in range(len(M)):
            if i != rk and M[i][c] % p: M[i] = [(x - M[i][c] * y) % p for x, y in zip(M[i], M[rk])]
        rk += 1
    return rk
def E(i, j, n=3): return tuple(tuple(int((a, b) == (i, j)) for b in range(n)) for a in range(n))
def isdiag(M): return all(M[i][j] == 0 for i in range(3) for j in range(3) if i != j)

def t1():
    p = 2; GL = [M for M in (tuple(tuple(v[3 * i:3 * i + 3]) for i in range(3)) for v in itertools.product((0, 1), repeat=9)) if det3(M, p)]
    E11, E22, E00 = E(1, 1), E(2, 2), E(0, 0)
    # pairs (P, Q) keeping E11, E22 diagonal: precompute
    good = [(P, tr(Q)) for P in GL for Q in GL if isdiag(mul(mul(P, E11, p), tr(Q), p)) and isdiag(mul(mul(P, E22, p), tr(Q), p))]
    n = full = agree = 0; bad = []
    for x01, x02, x10, x20, x11, x22 in itertools.product((0, 1), repeat=6):
        X = ((1, x01, x02), (x10, x11, 0), (x20, 0, x22)); n += 1
        q3 = any(isdiag(mul(mul(P, X, p), Qt, p)) for P, Qt in good)
        crit = (x10 * x02 == 0) and (x20 * x01 == 0)
        full += q3; agree += (q3 == crit)
        if not q3: bad.append((X, rank(X, p), rank(tuple(tuple((E00[i][j] - X[i][j]) % p for j in range(3)) for i in range(3)), p)))
    print('   F2: X with the extended-pivot hypothesis:', n, ' tensor full (Q = 3):', full, ' agreement with the criterion:', agree, 'of', n)
    print('   failures (X, rank X, rank(E_kk - X)):')
    for b in bad: print('    ', b)

def t2():
    p = 3; n = full = 0; E11, E22 = E(1, 1), E(2, 2); ex = None
    def inv(M):
        d = det3(M, p); di = pow(d, p - 2, p)
        cof = [[0] * 3 for _ in range(3)]
        for i in range(3):
            for j in range(3):
                r = [a for a in range(3) if a != i]; c = [a for a in range(3) if a != j]
                cof[j][i] = ((-1) ** (i + j) * (M[r[0]][c[0]] * M[r[1]][c[1]] - M[r[0]][c[1]] * M[r[1]][c[0]]) * di) % p
        return tuple(tuple(r) for r in cof)
    for x01, x02, x10, x20, x11, x22 in itertools.product(range(3), repeat=6):
        X = ((1, x01, x02), (x10, x11, 0), (x20, 0, x22)); n += 1
        ok = False
        for a in range(3):
            for b in range(3):
                M0 = tuple(tuple((X[i][j] + a * E11[i][j] + b * E22[i][j]) % p for j in range(3)) for i in range(3))
                if not det3(M0, p): continue
                Mi = inv(M0); N1 = mul(Mi, E11, p); N2 = mul(Mi, E22, p)
                if mul(N1, N2, p) == mul(N2, N1, p): ok = True
        crit = (x10 * x02 % p == 0) and (x20 * x01 % p == 0)
        full += ok
        if ok != crit and ex is None: ex = X
    print('   F3: X with the hypothesis:', n, ' commuting (full):', full, ' first disagreement with the criterion:', ex)

def t3():
    p = 2; vs = list(itertools.product((0, 1), repeat=3)); outer = lambda b, c: tuple(tuple(b[i] * c[j] for j in range(3)) for i in range(3))
    tot = viol_rank = viol_rule = 0
    for k in range(3):
        T = E(k, k); o = [k2 for k2 in range(3) if k2 != k]
        for b1, c1, b2, c2, b3, c3 in itertools.product(vs, repeat=6):
            R = tuple(tuple((T[i][j] + b1[i] * c1[j] + b2[i] * c2[j] + b3[i] * c3[j]) % 2 for j in range(3)) for i in range(3))
            for b4 in vs:
                for c4 in vs:
                    if outer(b4, c4) != R: continue
                    tot += 1; Bs = (b1, b2, b3, b4); Cs = (c1, c2, c3, c4)
                    if rank(Bs, p) + rank(Cs, p) > 5: viol_rank += 1
                    def side(V):
                        s = set(tuple(v[m] for m in o) for v in V if any(v[m] for m in o)); return len(s) <= 1
                    if not (side(Bs) or side(Cs)): viol_rule += 1
    print('   F2, r = 3: solutions of M_p + M_q = E_kk (all k):', tot, ' rank B + rank C > 5:', viol_rank, ' pattern rule violated:', viol_rule)

if __name__ == '__main__':
    {'t1': t1, 't2': t2, 't3': t3}[sys.argv[1]]()
