"""Round 1580: designs for the 5-clique flattening (F320).
For a choice of free cross-edge classes between parts A, B (left) and C, D, E (right), list the
5-set types (alpha, beta, gamma, delta, eps) = sizes of the intersection with A, B, C, D, E and
their number of free edges; report the maximal degree and the types attaining it."""
import itertools
parts = 'ABCDE'
def free_edges(t, free):
    cnt = 0
    for i, j in itertools.combinations(range(5), 2):
        pi, pj = parts[i], parts[j]
        if (pi + pj) in free or (pj + pi) in free:
            cnt += t[i] * t[j]
    return cnt
designs = {
  'full cross (L = AB, R = CDE)': {'AC', 'AD', 'AE', 'BC', 'BD', 'BE'},
  'option 2: ad, bc fixed': {'AC', 'BD', 'AE', 'BE'},
  'option 2b: ad, bc, ae fixed (apex only through b)': {'AC', 'BD', 'BE', 'AD', 'BC'},
  'cycle only (no E edges free)': {'AC', 'AD', 'BC', 'BD'},
}
for name, free in designs.items():
    best = -1; arg = []
    for t in itertools.product(range(6), repeat=5):
        if sum(t) != 5: continue
        f = free_edges(t, free)
        if f > best: best, arg = f, [t]
        elif f == best: arg.append(t)
    print('%-48s max degree %d attained by %s' % (name, best, arg))
