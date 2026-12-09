"""Round 1723 (R763): c_2(D) = max abs(eps^2 coefficient) of a real polynomial of degree <= D with abs(p) <= 1 on [-1, 1].
Claim (V. Markov coefficient theorem): c_2(D) = abs([x^2] T_D) for D even, abs([x^2] T_(D-1)) for D odd, i.e. D^2/2 or (D-1)^2/2.
LP on a grid of 4001 points (scipy linprog), maximizing the x^2 coefficient; the grid value is an upper bound up to discretization."""
import numpy as np
from numpy.polynomial import chebyshev as C
from scipy.optimize import linprog

def cheb_c2(d):
    return abs(C.cheb2poly([0] * d + [1])[2]) if d >= 2 else 0.0

for D in range(2, 9):
    xs = np.cos(np.linspace(0, np.pi, 4001))
    V = np.vander(xs, D + 1, increasing=True)
    c = np.zeros(D + 1); c[2] = -1.0
    res = linprog(c, A_ub=np.vstack([V, -V]), b_ub=np.ones(2 * len(xs)), bounds=[(None, None)] * (D + 1), method='highs')
    lp = -res.fun
    pred = cheb_c2(D if D % 2 == 0 else D - 1)
    print('D=%d: LP max %.6f, Chebyshev prediction %.6f (= %s), difference %.2e' % (D, lp, pred, '%d^2/2' % (D if D % 2 == 0 else D - 1), lp - pred))
