"""Round 514: forced-quadric independence (FQI) statistics: for each cubic T and each killer K of dim d, the rank of the family of forced
quadrics C_1..C_d (T = sum f_j C_j mod (K)^2) modulo (K). FQI means rank = d."""
import itertools
import r488
from r488 import subspaces, is_killer, to_y, coords, rref
from collections import Counter
def forced_rank(T, K, n):
    r488.N = n
    Sy = to_y(T, coords(K)); d = len(K)
    C = [set() for _ in range(d)]
    for m in Sy:
        k = m & ((1 << d) - 1)
        if bin(k).count('1') == 1: C[k.bit_length() - 1].add(m >> d)
    idx = {}; vecs = []
    for P in C:
        v = 0
        for m in P: idx.setdefault(m, len(idx)); v |= 1 << idx[m]
        vecs.append(v)
    return len(rref(vecs))
if __name__ == '__main__':
  CASES = {'xuv': ([(0, 1, 2)], 3, 1), 'A': ([(0,2,4),(0,2,5),(0,3,5),(1,2,5),(1,3,4)], 6, 2), 'B': ([(0,4,5),(1,2,3)], 6, 2),
           'det3': ([(a, 3 + b, 6 + c) for a, b, c in itertools.permutations(range(3))], 9, 2)}
  for name, (Tl, n, s) in CASES.items():
      T = {sum(1 << a for a in m) for m in Tl}
      for d in range(1, min(2 * s + 1, n) + 1):
          c = Counter()
          for K in subspaces(list(range(n)), d):
              r488.N = n
              if not is_killer(T, K)[0]: continue
              c[forced_rank(T, K, n)] += 1
          if c: print(f'{name} (s={s}) killers of dim {d}: forced-quadric rank histogram {dict(sorted(c.items()))}  (FQI = rank {d})', flush=True)
