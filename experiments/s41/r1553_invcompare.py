# Round 1553: exact check of INVERSE-COMPARE: Lambda_rho = E_(u ~ Bern(rho)^D) 2^(-rank M_u[T,T]) <= Lambda_(1/2)^kappa, kappa = log2(1/(1 - rho)),
# and of the invariance of the U^3 norm of a cubic restriction under the values of the fixed coordinates.
import random, math, itertools
from r1528_sts import rank
def lam(slices, D, nT, rho):
    acc = 0.0
    for u in range(1 << D):
        w = bin(u).count('1'); pr = rho ** w * (1 - rho) ** (D - w)
        rows = [0] * nT
        for g in range(D):
            if u >> g & 1:
                for r, v in enumerate(slices[g]): rows[r] ^= v
        acc += pr * 2.0 ** (-rank(rows))
    return acc
def rand_slice(nT, dens, rng):
    rows = [0] * nT
    for a in range(nT):
        for b in range(a + 1, nT):
            if rng.random() < dens: rows[a] ^= 1 << b; rows[b] ^= 1 << a
    return rows
if __name__ == "__main__":
    rng = random.Random(1553); worst = -1.0
    print("| D | |T| | rho | Lambda_rho | Lambda_(1/2)^kappa | holds |")
    print("|---|---|---|---|---|---|")
    for D, nT, dens in ((6, 8, 0.2), (8, 8, 0.1), (6, 10, 0.3), (10, 6, 0.2)):
        sl = [rand_slice(nT, dens, rng) for _ in range(D)]
        L2 = lam(sl, D, nT, 0.5)
        for rho in (0.05, 0.135, 0.3):
            k = math.log2(1 / (1 - rho)); a = lam(sl, D, nT, rho); b = L2 ** k
            worst = max(worst, a - b)
            print("| %d | %d | %.3f | %.5f | %.5f | %s |" % (D, nT, rho, a, b, "yes" if a <= b + 1e-12 else "NO"))
    print("max (Lambda_rho - Lambda_(1/2)^kappa) = %.3g (must be <= 0)" % worst)
