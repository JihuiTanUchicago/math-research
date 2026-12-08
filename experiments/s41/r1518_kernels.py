"""Round 1518: numerical support for C1411. (i) corank of H and of H + I for random symmetric zero-diagonal F2 matrices
   with edge density s = 2p(1-p), p = e^(-2), sizes 20..200; (ii) deficiency def(h) = dim ker(H_A (x) I + I (x) H_B) for
   halves A, B, n up to 100 (via the rank of the Kronecker-sum matrix)."""
import math, random, sys
sys.path.insert(0, 'experiments/s41')
from r1516_trirank import rank_bits
from r1517_kron import kron_rank


def sym(m, s, rng):
    rows = [0] * m
    for i in range(m):
        for j in range(i + 1, m):
            if rng.random() < s:
                rows[i] |= 1 << j
                rows[j] |= 1 << i
    return rows


if __name__ == "__main__":
    p = math.exp(-2)
    s = 2 * p * (1 - p)
    rng = random.Random(1518)
    for m in (20, 50, 100, 200):
        c0 = []
        c1 = []
        for _ in range(40):
            H = sym(m, s, rng)
            c0.append(m - rank_bits(H))
            c1.append(m - rank_bits([H[i] ^ (1 << i) for i in range(m)]))
        print("m = %d: corank(H) mean %.2f max %d; corank(H + I) mean %.2f max %d" % (m, sum(c0) / 40, max(c0), sum(c1) / 40, max(c1)), flush=True)
    for n in (40, 60, 80, 100):
        defs = []
        for _ in range(10 if n <= 80 else 5):
            r, N = kron_rank(n, s, rng)
            defs.append(N - r)
        print("n = %d: Kronecker deficiency samples %s" % (n, defs), flush=True)
