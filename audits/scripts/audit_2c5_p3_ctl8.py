"""Auditor run 269: controls for audit_2c5_p3_lib (Lemmas 3.1, 3.2, 3.4 as implemented).
Planted decompositions with t = 4, r = 8, n = 20: l_i, m_i = variables 0..7 (so B = J in this basis), quadrics
A_1..A_3, B_1..B_3 = the six 2 x 2 minors of a random 2 x 4 matrix of linear forms arranged so that (S) is the
Pluecker relation, A_4 = B_4 random (square zero). Then T := sum l_i B_i + m_i A_i."""
import random, sys, time
from audit_2c5_p3_lib import *
random.seed(269)
n = 20
def rq(): return {a for a in (1 << i | 1 << j for i in range(n) for j in range(i + 1, n)) if random.random() < .3}
def rl(): return {1 << i for i in range(n) if random.random() < .4}
J = [0] * 8
for i in range(4): J[2 * i] |= 1 << (2 * i + 1); J[2 * i + 1] |= 1 << (2 * i)
npos = nneg = nneg_fail = 0; t0 = time.time(); stats = []
for trial in range(40):
    x = [rl() for _ in range(4)]; y = [rl() for _ in range(4)]
    p = lambda i, j: mulp(x[i], y[j]) ^ mulp(x[j], y[i])
    A = [p(0, 1), p(0, 2), p(0, 3)]; Bq = [p(2, 3), p(1, 3), p(1, 2)]
    q4 = rq(); A.append(q4); Bq.append(set(q4))
    S = set()
    for i in range(4): S ^= mulp(A[i], Bq[i])
    assert not S                                         # (S)
    T = set()
    for i in range(4): T ^= mulp({1 << (2 * i)}, Bq[i]) ^ mulp({1 << (2 * i + 1)}, A[i])
    if not all(m & 255 for m in T): continue
    C, tau = graded(T, 8); free = list(range(8, 20))
    # Lemma 3.1: C_j = K-degree-0 part of Q_j; Q for l_i is B_i, for m_i is A_i
    Q = [None] * 8
    for i in range(4): Q[2 * i] = Bq[i]; Q[2 * i + 1] = A[i]
    assert all(C[j] == {m for m in Q[j] if not m & 255} for j in range(8))
    P = set()
    for i in range(4): P ^= mulp(C[2 * i], C[2 * i + 1])
    assert not P                                         # first order with B = J
    assert second_order_r8(C, tau, J, free, W=220)       # second order with B = J
    npos += 1
    # negative controls: (a) the convention k > l on the right side of (SO)
    tau2 = {(k, l): tau[(min(7 - k, 7 - l), max(7 - k, 7 - l))] for (k, l) in tau}
    # (b) a different nondegenerate matrix B' (random symplectic change that is not a first-order solution is irrelevant:
    #     (SO) is tested as a condition on D = B' C)
    B2 = [0] * 8
    perm = [1, 2, 3, 0, 5, 6, 7, 4]
    for i in range(8):
        for j in range(8):
            if J[i] >> j & 1: B2[perm[i]] |= 1 << perm[j]
    r1 = second_order_r8(C, tau2, J, free); r2 = second_order_r8(C, tau, B2, free)
    nneg += 2; nneg_fail += (not r1) + (not r2)
print("planted decompositions (Pluecker type), Lemma 3.1, first order, (SO) with B = J: %d of %d pass" % (npos, npos))
print("controls (scrambled tau; another matrix B): %d of %d fail (SO)" % (nneg_fail, nneg), "| %.0f s" % (time.time() - t0))
