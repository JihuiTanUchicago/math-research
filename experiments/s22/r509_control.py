"""Positive controls for the rank-4 tests: planted decompositions with random forms in 12 variables.
 symplectic type: (A1)(B1) + (a l2 + R1)(a m2 + R2 + X) + (a l3 + X)(a m3 + R1), A1 = R1, B1 = R2  ((S): R1R2 + R1R2 + R1X + XR1 = 0)
 isotropic type: (R1)(a m1 + R2) + (R1)(a m2 + R2 + X) + (a l3 + X)(a m3 + R1)."""
import random, itertools
import r488
from r488 import rref, mul_lin, to_y, coords
from r509_rank4 import isotropic_excluded, prod, forced, N
from r509_symp import is_product
r488.N = N
rng = random.Random(9)
rq = lambda: {(1 << a) | (1 << b) for a, b in itertools.combinations(range(N), 2) if rng.random() < 0.15}
ok_s = ok_i = 0
for t in range(5):
    while True:
        F = [rng.randrange(1, 1 << N) for _ in range(4)]
        if len(rref(F)) == 4: break
    l2, m2, l3, m3 = F; R1, R2, X = rq(), rq(), rq()
    T = mul_lin(R2 ^ X, l2) ^ mul_lin(R1, m2) ^ mul_lin(R1, l3) ^ mul_lin(X, m3)
    Sy = to_y(T, coords([l2, m2, l3, m3])); C = forced(Sy, 4)
    W = prod(C[0], C[1]) ^ prod(C[2], C[3])
    ok_s += (not W) or is_product(W, N - 4)
    m1, m2b, l3b, m3b = F
    T2 = mul_lin(R1, m1) ^ mul_lin(R1, m2b) ^ mul_lin(R1, l3b) ^ mul_lin(X, m3b)   # (L): m A for each pair
    K = sorted(rref(F))
    ok_i += not isotropic_excluded(T2, K, sorted(rref([l3b, m3b])))
print(f'symplectic-type control: {ok_s}/5 planted W recognised as products; isotropic-type control: {ok_i}/5 not excluded')
