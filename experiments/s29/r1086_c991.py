# Round 1086 (item 43 first step): square classes of hyperdeterminants of rational 2x2x2 restrictions of small algebra
# tensors over Q. Q_Q(T) >= 2 iff some restriction (A, B, C : Q^3 -> Q^2) has hyperdeterminant a nonzero rational square.
import random
from fractions import Fraction
from math import isqrt
def mult_tensor(minpoly):  # K = Q[x]/(f), f monic degree 3 given by coefficients [c0, c1, c2] of x^3 + c2 x^2 + c1 x + c0
    c0, c1, c2 = minpoly
    def reduce(p):  # p list of coeffs low->high, reduce mod f
        p = p[:] + [0]*(5 - len(p))
        for d in range(4, 2, -1):
            a = p[d]; p[d] = 0
            p[d-3] -= a*c0; p[d-2] -= a*c1; p[d-1] -= a*c2
        return p[:3]
    T = [[[0]*3 for _ in range(3)] for _ in range(3)]
    for i in range(3):
        for j in range(3):
            prod = [0]*5; prod[i+j] = 1
            r = reduce(prod)
            for k in range(3): T[i][j][k] = r[k]
    return T
def restrict(T, A, B, C):
    return [[[sum(A[a][i]*B[b][j]*C[c][k]*T[i][j][k] for i in range(3) for j in range(3) for k in range(3))
              for c in range(2)] for b in range(2)] for a in range(2)]
def hyperdet(t):
    a = lambda i, j, k: t[i][j][k]
    return (a(0,0,0)**2*a(1,1,1)**2 + a(0,0,1)**2*a(1,1,0)**2 + a(0,1,0)**2*a(1,0,1)**2 + a(1,0,0)**2*a(0,1,1)**2
            - 2*(a(0,0,0)*a(0,0,1)*a(1,1,0)*a(1,1,1) + a(0,0,0)*a(0,1,0)*a(1,0,1)*a(1,1,1) + a(0,0,0)*a(1,0,0)*a(0,1,1)*a(1,1,1)
                 + a(0,0,1)*a(0,1,0)*a(1,0,1)*a(1,1,0) + a(0,0,1)*a(1,0,0)*a(0,1,1)*a(1,1,0) + a(0,1,0)*a(1,0,0)*a(0,1,1)*a(1,0,1))
            + 4*(a(0,0,0)*a(0,1,1)*a(1,0,1)*a(1,1,0) + a(0,0,1)*a(0,1,0)*a(1,0,0)*a(1,1,1)))
def squarefree(n):
    if n == 0: return 0
    s = -1 if n < 0 else 1; n = abs(n); out = 1; p = 2
    while p*p <= n:
        while n % (p*p) == 0: n //= p*p
        if n % p == 0: out *= p; n //= p
        p += 1
    return s*out*n
rng = random.Random(1)
cases = {"Q(cbrt 2): x^3-2": (-2, 0, 0), "cyclic cubic x^3-3x+1": (1, -3, 0), "Q(sqrt2) x Q via x^3-2x... (x^3 - 2x)": (0, -2, 0)}
for name, f in cases.items():
    T = mult_tensor(f); classes = {}
    for _ in range(4000):
        A = [[rng.randint(-2, 2) for _ in range(3)] for _ in range(2)]
        B = [[rng.randint(-2, 2) for _ in range(3)] for _ in range(2)]
        C = [[rng.randint(-2, 2) for _ in range(3)] for _ in range(2)]
        d = hyperdet(restrict(T, A, B, C))
        if d: classes[squarefree(d)] = classes.get(squarefree(d), 0) + 1
    top = sorted(classes.items(), key=lambda kv: -kv[1])[:12]
    print(f"{name}: {len(classes)} square classes; square (class 1) hit {classes.get(1, 0)} times; most frequent {top}")
