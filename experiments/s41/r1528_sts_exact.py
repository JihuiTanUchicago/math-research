# Exact check at m = 4 (N = 15): bias of the projective STS cubic under p-biased measure vs E_h (1 - pi0)^(sigma_h/2),
# and the identity sum of rows of M_h over supp h = 0 (h^2 = aug(h) in F2[F2^m]).
import math, itertools
from r1528_sts import sigma, pi0, s, p
m = 4; G = 1 << m; N = G - 1
lines = sorted({tuple(sorted((a, b, a ^ b))) for a in range(1, G) for b in range(1, G) if a != b})
def val(x):
    return sum(x[a] & x[b] & x[c] for a, b, c in lines) & 1
for pp in (p, 0.1, 0.25):
    ss = 2*pp*(1-pp); q = pp*pp/(pp*pp+(1-pp)**2); pz = 2*q*(1-q)
    bias = 0.0; bound = 0.0; viol = 0
    for mask in range(1 << N):
        x = [0] + [(mask >> i) & 1 for i in range(N)]
        w = sum(x)
        pr = pp**w * (1-pp)**(N-w)
        bias += pr * (-1)**val(x)
        a, b = sigma(m, x)
        if b > a - 1 or (a % 2 == 1 and b < a - 1): viol += 1
        bound += ss**w * (1-ss)**(N-w) * (1-pz)**(b/2)
    print("p = %.4f: |bias|^2 = %.6f, bound E_h (1-pi0)^(sigma/2) = %.6f, lines = %d, sigma rule violations = %d" % (pp, bias*bias, bound, len(lines), viol))
