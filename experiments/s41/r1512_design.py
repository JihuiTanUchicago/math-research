"""Round 1512: the cubic C = sum of the 10 triples 012 015 024 045 123 125 135 234 245 345 on 6 variables (a 2-(6,3,2)
   design: every pair lies in exactly two triples), Q = 0, nu = 2 ({012} and {345} are disjoint). Checks max_T X_T,
   C1402 at j = 2, and the bias-level consequence E_T[2^(-X_T)] <= (1 - s^3/2)^nu."""
import itertools, sys
sys.path.insert(0, 'experiments/s41')
from r1502_cubic import XT, nu
mons = [tuple(map(int, t)) for t in "012 015 024 045 123 125 135 234 245 345".split()]
n = 6
pairs = {}
for m in mons:
    for p in itertools.combinations(m, 2):
        pairs[p] = pairs.get(p, 0) + 1
print("pair multiplicities:", sorted(set(pairs.values())), "; nu =", nu(mons))
X = {T: XT(mons, n, T) for T in range(1 << n)}
print("max_T X_T =", max(X.values()))
for s in (0.1, 0.25, 0.5):
    w = lambda T: s ** bin(T).count('1') * (1 - s) ** (n - bin(T).count('1'))
    p2 = sum(w(T) for T in X if X[T] >= 2)
    p1 = sum(w(T) for T in X if X[T] >= 1)
    f = sum(w(T) * 2 ** (-X[T]) for T in X)
    print("s = %.2f: P(X >= 1) = %.5f vs P(Bin(2,s^3) >= 1) = %.5f; P(X >= 2) = %.5f vs s^6 = %.2e; E[2^-X] = %.6f vs (1 - s^3/2)^2 = %.6f" % (s, p1, 1 - (1 - s ** 3) ** 2, p2, s ** 6, f, (1 - s ** 3 / 2) ** 2))
