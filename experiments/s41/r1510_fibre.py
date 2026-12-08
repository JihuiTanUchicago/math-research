"""Round 1510: fibre relaxation for the j = 1 product bound. Fix R = T minus the 3 nu family vertices; a fibre is the
   set of patterns S on nu disjoint triples, weight w(S) = s^|S| (1-s)^(3 nu - |S|). The only constraint used is the
   Deletion Lemma: Z(S) = 1 and m_l inside S imply Z(S - x) = 0 for every x in m_l. The maximum of sum w(S) Z(S) under
   these constraints (an integer program) is compared with (1 - s^3)^nu. If the maximum never exceeds it for s <= 1/2,
   the product bound P(M_T = 0 on T) <= (1 - s^3)^nu follows fibre by fibre."""
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds


def fibre_max(nu, s):
    N = 3 * nu
    pats = list(range(1 << N))
    w = np.array([s ** bin(S).count('1') * (1 - s) ** (N - bin(S).count('1')) for S in pats])
    rows = []
    for S in pats:
        for l in range(nu):
            m = 7 << (3 * l)
            if S & m == m:
                for t in range(3):
                    x = 1 << (3 * l + t)
                    r = np.zeros(len(pats))
                    r[S] = 1
                    r[S & ~x] = 1
                    rows.append(r)
    A = np.array(rows)
    res = milp(c=-w, constraints=LinearConstraint(A, -np.inf, 1), integrality=np.ones(len(pats)), bounds=Bounds(0, 1))
    return -res.fun


if __name__ == "__main__":
    for nu in (1, 2, 3):
        for s in (0.05, 0.1, 0.2, 0.3, 0.4, 0.5):
            mx = fibre_max(nu, s)
            print("nu = %d, s = %.2f: fibre maximum %.6f, target (1 - s^3)^nu = %.6f, ok = %s" % (nu, s, mx, (1 - s ** 3) ** nu, mx <= (1 - s ** 3) ** nu + 1e-12), flush=True)
