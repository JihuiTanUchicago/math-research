#!/usr/bin/env python3
"""Audit run 153, second part (R830, R831; MILESTONE_B Sections 658, 659). Independent of r1790_window.py and
r1791_ek.py; uses the linear solver consistent() of audit_r1772_r1773_linear.py (run 151).
Minimal dependent window p_0 -> ... -> p_m of a directed cycle: p_0..p_(m-1) = e_0..e_(m-1), p_m = sum over J
(0 in J, J != {0}), predecessor q -> p_0.
  outside M : q = e_m outside the span, all J, m = 2..M                       (658.2)
  inside M  : q = sum over K, q nonzero and not in {p_0..p_(m-1)} (q = p_m allowed: closed cycle), m = 2..M (658.3)
  ek M      : abstract solutions (T, K', X) of E_2..E_(m-1), m = 4..M          (659.2, 659.3), listed
Conditions: (A) on every arc, (I) im M_p inside span(p, pred p) at every point with a predecessor in the list."""
import sys, os, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
_argv = sys.argv; sys.argv = [_argv[0], 'none']
from audit_r1772_r1773_linear import consistent
sys.argv = _argv
def subsets_J(m):
    for bits in range(1, 1 << (m - 1)):          # nonempty subset of {1..m-1}, plus 0
        yield 1 | (bits << 1)
def outside(M):
    for m in range(2, M + 1):
        n = ok = 0
        for J in subsets_J(m):
            pts = [1 << i for i in range(m)] + [J, 1 << m]
            arcs = [(i, i + 1) for i in range(m)] + [(m + 1, 0)]
            n += 1; ok += consistent(m + 1, pts, arcs)
        print('outside m = %d: %d systems, %d consistent' % (m, n, ok), flush=True)
def inside(M):
    for m in range(2, M + 1):
        n = 0; good = []
        for J in subsets_J(m):
            for q in range(1, 1 << m):
                if q & (q - 1) == 0: continue    # a path point p_0..p_(m-1)
                n += 1
                if q == J:
                    pts = [1 << i for i in range(m)] + [J]; arcs = [(i, i + 1) for i in range(m)] + [(m, 0)]
                else:
                    pts = [1 << i for i in range(m)] + [J, q]; arcs = [(i, i + 1) for i in range(m)] + [(m + 1, 0)]
                if consistent(m, pts, arcs): good.append((J, q))
        show = lambda x: '{' + ','.join(str(i) for i in range(m) if x >> i & 1) + '}'
        print('inside m = %d: %d systems, %d consistent: %s' % (m, n, len(good), '; '.join('J = %s, K = %s' % (show(J), show(q)) for J, q in good)), flush=True)
def ek(M):
    for m in range(4, M + 1):
        sols = []
        for J in subsets_J(m):
            T = J | (1 << m); t = lambda i: T >> i & 1
            for Kp in range(2, 1 << m, 2):       # K' = K minus {0}, nonempty subset of {1..m-1}
                choices = []
                for k in range(2, m):
                    choices.append((0, 1) if (Kp & ~((1 << k) | (1 << (k - 1)))) == 0 else (0,))
                for X in itertools.product(*choices):
                    good = True
                    for k in range(2, m):
                        x = X[k - 2]
                        ck = (t(k) + t(k + 1) + x * (Kp >> k & 1)) & 1
                        ck1 = (t(k - 1) + x * (Kp >> (k - 1) & 1)) & 1
                        if ck or ck1: good = False; break
                    if good: sols.append((T, Kp, X))
        show = lambda x, hi: '{' + ','.join(str(i) for i in range(hi + 1) if x >> i & 1) + '}'
        print('E_k m = %d: %d abstract solutions: %s' % (m, len(sols), '; '.join('T = %s, K\' = %s, Z = %s' % (show(T, m), show(Kp, m), [k for k in range(2, m) if X[k - 2]]) for T, Kp, X in sols)), flush=True)
if __name__ == '__main__':
    mode, M = sys.argv[1], int(sys.argv[2])
    {'outside': outside, 'inside': inside, 'ek': ek}[mode](M)
