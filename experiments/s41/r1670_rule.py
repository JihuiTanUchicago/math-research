"""Round 1670: selection rules for C1497. Normal form B(x,z) = x o z + A(x,z) on F2^d, Pr = Pr[B = 0], p_t = Pr[B_t = 0] with coordinate t
deleted from variables and target. C1497: max_t p_t >= (4/3) Pr. Rules tested:
  BEST: argmax p_t (equivalent to C1497); AVG: mean_t p_t >= (4/3) Pr (averaging version, would give a proof by averaging);
  SPARSE: t minimizing the number of nonzero entries A_k[t][j] plus A_t[i][j] (entries touching t);
  SUM: (sum over t of p_t) >= (4/3) d Pr is AVG."""
import itertools, random, math
import numpy as np
from r1669_step import rank2, alt

def prob(A, d, keep):
    idx = keep; dd = len(idx); tot = 0.0
    for lam in itertools.product((0, 1), repeat=dd):
        M = np.diag(np.array(lam, dtype=np.int64))
        for kk, k in enumerate(idx):
            if lam[kk]: M = M ^ A[k][np.ix_(idx, idx)]
        tot += 2.0 ** -rank2(M)
    return tot / 2 ** dd

def main():
    rng = random.Random(1670)
    for d in (3, 4, 5, 6):
        e = d * (d - 1) // 2
        if d == 3: cases = itertools.product(range(2 ** e), repeat=d)
        else: cases = ([rng.randrange(2 ** e) for _ in range(d)] for _ in range({4: 3000, 5: 600, 6: 120}[d]))
        n = fb = fa = fs = fsh = 0; worst_avg = 0
        for bits in cases:
            A = [alt(d, b) for b in bits]; n += 1
            P = prob(A, d, list(range(d)))
            pt = [prob(A, d, [i for i in range(d) if i != t]) for t in range(d)]
            fb += max(pt) < 4 / 3 * P - 1e-12
            fa += np.mean(pt) < 4 / 3 * P - 1e-12
            worst_avg = max(worst_avg, P / np.mean(pt))
            touch = [sum(int(A[k][t, j]) for k in range(d) for j in range(d)) + int(A[t].sum()) for t in range(d)]
            ts = int(np.argmin(touch)); fs += pt[ts] < 4 / 3 * P - 1e-12
        print('d = %d: cases %d; failures BEST %d, AVG %d (max Pr/mean p_t %.4f, need <= 0.75), SPARSE %d' % (d, n, fb, fa, worst_avg, fs))

if __name__ == '__main__':
    main()
