"""Round 1623 (R665): log-supermodularity of pi(A) = P(W_A = 0) for bilinear W = (x^T M_g y)_g.
SUPMOD: pi(A u B) pi(A n B) >= pi(A) pi(B) for all A, B in [k].
Proved for A n B empty by rank subadditivity; tested for all pairs (A, B) at k = 3, 4 on random families.
Also checks the HAN step: SUPMOD implies (I2) (sum_g log pi([k]-g) <= (k-1) log pi([k])), verified on the same data."""
import random, math, itertools, sys
sys.path.insert(0, '.')
from r1622_corr import U_of

def pis(Ms, n, k):
    X = 1 << n
    Us = [U_of(Ms, n, k, x) for x in range(X)]
    pi = {}
    for A in range(1 << k):
        tot = 0.0
        for U in Us:
            proj = {u & A for u in U}
            tot += 1 / len(proj)
        pi[A] = tot / X
    return pi

def run(rng, k, n, trials):
    viol = viol_disj = viol_i2 = 0; worst = 0.0; nontriv_tight = 0
    for _ in range(trials):
        dens = rng.choice([0.2, 0.4, 0.6])
        Ms = [[sum((rng.random() < dens) << j for j in range(n)) for _ in range(n)] for _ in range(k)]
        pi = pis(Ms, n, k)
        for A in range(1 << k):
            for B in range(1 << k):
                r = pi[A] * pi[B] / (pi[A | B] * pi[A & B])
                worst = max(worst, r)
                if r > 1 + 1e-12:
                    viol += 1
                    if A & B == 0: viol_disj += 1
        full = (1 << k) - 1
        if sum(math.log(pi[full & ~(1 << g)]) for g in range(k)) > (k - 1) * math.log(pi[full]) + 1e-12: viol_i2 += 1
    return viol, viol_disj, worst, viol_i2

if __name__ == '__main__':
    rng = random.Random(1623)
    for k, n, tr in ((3, 3, 1500), (3, 4, 800), (4, 3, 800), (4, 4, 400)):
        v, vd, w, vi = run(rng, k, n, tr)
        print('k', k, 'n', n, 'families', tr, ': SUPMOD violations', v, '(disjoint A, B:', vd, ') max ratio', round(w, 4), '; (I2) violations', vi)
