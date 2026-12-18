"""Auditor run 269: second control for fo223.first_order_r7 with a less degenerate planted family:
A_1 B_1 + A_2 B_2 = (ab)(cd) + (ac)(bd) = 0 and A_3 B_3 + A_4 B_4 = (a'b')(c'd') + (a'c')(b'd') = 0, a..d' random linear forms."""
import random
from audit_2c5_p3_lib import *
from audit_2c5_p3_fo223 import first_order_r7
random.seed(3269); n = 20
def rl(): return {1 << i for i in range(n) if random.random() < .4}
good = 0; hist = []
for trial in range(12):
    a, b, c, d, a2, b2, c2, d2 = [rl() for _ in range(8)]
    A = [mulp(a, b), mulp(a, c), mulp(a2, b2), mulp(a2, c2)]; Bq = [mulp(c, d), mulp(b, d), mulp(c2, d2), mulp(b2, d2)]
    S = set()
    for i in range(4): S ^= mulp(A[i], Bq[i])
    assert not S
    l = [{1 << 0}, {1 << 2}, {1 << 4}, {1 << 6}]; m = [{1 << 1}, {1 << 3}, {1 << 5}, set()]
    T = set()
    for i in range(4): T ^= mulp(l[i], Bq[i]) ^ mulp(m[i], A[i])
    C, tau = graded(T, 7)
    res = dict(first_order_r7(C, list(range(7, 20))))
    good += 64 in res; hist.append(len(res))
print("planted direction admissible in %d of 12; number of admissible u per instance:" % good, hist)
# negative control: random forced quadrics (T = sum f_j C_j with random C_j in the free variables)
neg = []
for trial in range(6):
    C = [{mm for mm in (1 << i | 1 << j for i in range(7, 20) for j in range(i + 1, 20)) if random.random() < .3} for _ in range(7)]
    neg.append(len(first_order_r7(C, list(range(7, 20)))))
print("random forced quadrics: admissible u per instance:", neg)
