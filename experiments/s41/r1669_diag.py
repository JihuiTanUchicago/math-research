"""Round 1669: exhaustive test of C1496 (Pr_{x,z}[B(x,z) = 0] <= (3/4)^(rank D), D(x) = B(x,x)) for all symmetric bilinear
B: F2^n x F2^n -> F2^m with (n, m) in {(2,1),(2,2),(2,3),(3,1),(3,2),(3,3),(4,1),(4,2)}, and of the hyperplane step:
there is a hyperplane H with rank(D|H) >= rank D - 1 and Pr[B = 0] <= (3/4) Pr_H[B|H = 0]."""
import itertools, math
import numpy as np

def run(n, m):
    pairs = [(a, b) for a in range(n) for b in range(a, n)]
    P = len(pairs); X = np.array([[(h >> i) & 1 for i in range(n)] for h in range(2 ** n)], dtype=np.int64)
    # monomial table: for each pair (a,b), value x_a z_b + x_b z_a (a<b) or x_a z_a, over all (x,z)
    mono = np.zeros((P, 2 ** n, 2 ** n), dtype=np.int64)
    for i, (a, b) in enumerate(pairs):
        if a == b: mono[i] = np.outer(X[:, a], X[:, a])
        else: mono[i] = (np.outer(X[:, a], X[:, b]) + np.outer(X[:, b], X[:, a])) % 2
    mono = mono.reshape(P, -1)
    # all scalar forms
    coeff = np.array([[(c >> i) & 1 for i in range(P)] for c in range(2 ** P)], dtype=np.int64)
    vals = (coeff @ mono) % 2                     # (2^P, 4^n) values of each scalar form
    diag = np.array([[(c >> i) & 1 for i, (a, b) in enumerate(pairs) if a == b] for c in range(2 ** P)])
    worst = 0.0; viol = 0; total = 0
    for combo in itertools.product(range(2 ** P), repeat=m):
        if list(combo) != sorted(combo): continue
        nz = np.zeros(4 ** n, dtype=bool)
        for c in combo: nz |= vals[c].astype(bool)
        pr = 1 - nz.mean()
        Dm = diag[list(combo)]
        rows = [int(''.join(map(str, Dm[:, a])), 2) for a in range(n)]
        basis = []
        for x in rows:
            for b in basis: x = min(x, x ^ b)
            if x: basis.append(x)
        d = len(basis); total += 1
        if d:
            r = d / -math.log2(pr) if pr < 1 else float('inf')
            worst = max(worst, r)
            if pr > 0.75 ** d + 1e-12: viol += 1
    return total, viol, worst

if __name__ == '__main__':
    for n, m in ((2, 1), (2, 2), (2, 3), (3, 1), (3, 2), (3, 3), (4, 1), (4, 2)):
        t, v, w = run(n, m)
        print('n = %d m = %d: maps %d, violations of (3/4)^d: %d, max d/arank %.4f' % (n, m, t, v, w))
