"""Round 1519: checks for the second van der Corput step on triangle parity. For random h (iid Bernoulli(s)) on the edges
   of K_n, R = supp h, M_h the cherry matrix ((M_h)_(ab,ac) = h_bc): (i) the star rows {va : h_va = 1} of M_h restricted
   to R have rank |N_h(v)| - 1 (incidence matrix of the complete graph on N_h(v)); (ii) for h' with coordinates
   Bernoulli(1/2) on R and Bernoulli(2 p_*(1 - p_*)) off R, the empirical P((M_h h')_R = 0) is compared with the bound
   (1 - pi_0)^rank(M_h[R, :]), pi_0 = 2 p_* (1 - p_*)."""
import itertools, math, random, sys
sys.path.insert(0, 'experiments/s41')
from r1516_trirank import rank_bits

p = math.exp(-2)
s = 2 * p * (1 - p)
ps = p * p / (p * p + (1 - p) ** 2)
pi0 = 2 * ps * (1 - ps)


def setup(n, rng):
    E = list(itertools.combinations(range(n), 2))
    idx = {e: i for i, e in enumerate(E)}
    h = [rng.random() < s for _ in E]
    cols = [0] * len(E)   # column-wise adjacency of M_h (symmetric)
    for a, b, c in itertools.combinations(range(n), 3):
        for (e, f, g) in (((a, b), (a, c), (b, c)), ((a, b), (b, c), (a, c)), ((a, c), (b, c), (a, b))):
            if h[idx[g]]:
                cols[idx[e]] ^= 1 << idx[f]
                cols[idx[f]] ^= 1 << idx[e]
    return E, idx, h, cols


if __name__ == "__main__":
    rng = random.Random(1519)
    print("s = %.4f, p_* = %.5f, pi_0 = %.5f, base 1 - pi_0 = %.5f" % (s, ps, pi0, 1 - pi0))
    for n in (12, 16, 24, 40):
        E, idx, h, M = setup(n, rng)
        R = [i for i in range(len(E)) if h[i]]
        Rmask = sum(1 << i for i in R)
        rowsR = [M[i] for i in R]
        rk = rank_bits(rowsR)
        v = 0
        Nv = [a for a in range(1, n) if h[idx[(0, a)]]]
        star = [M[idx[(0, a)]] for a in Nv]
        rk_star = rank_bits(star)
        line = "n = %d: |R| = %d, rank(M[R,:]) = %d, |N_h(0)| = %d, rank of star rows = %d" % (n, len(R), rk, len(Nv), rk_star)
        if n <= 16:
            hits = 0
            T = 200000
            for _ in range(T):
                hp = 0
                for i in range(len(E)):
                    if rng.random() < (0.5 if h[i] else pi0):
                        hp |= 1 << i
                ell = 0
                x = hp
                while x:
                    i = (x & -x).bit_length() - 1
                    ell ^= M[i]
                    x &= x - 1
                if ell & Rmask == 0:
                    hits += 1
            line += "; empirical P(ell_R = 0) = %.5f <= bound (1 - pi_0)^rank = %.5f" % (hits / T, (1 - pi0) ** rk)
        print(line, flush=True)
