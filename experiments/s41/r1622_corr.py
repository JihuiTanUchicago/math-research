"""Round 1622 (R664): bilinear W = (x^T M_g y)_g, U_x = {(x^T M_g y)_g : y}, b_x = 1/|U_x|, q(x) ~ b_x.
(1) (I2): prod_g P(W_(-g) = 0) <= P(W = 0)^(k-1), via the structure lemma
    P(W = 0) = E_x b_x, P(W_(-g) = 0) = E_x b_x (1 + I_g(x)), I_g(x) = [e_g in U_x].
(2) sufficient condition SC: E_q prod_g (1 + I_g) >= prod_g (1 + E_q I_g).
(3) weaker sufficient condition WC: prod_g (1 + E_q I_g) <= E_q |U_x| (equivalent to (I2)).
Random instances k = 3, 4; n = 3, 4; slice densities 0.2 - 0.6."""
import random

def U_of(Ms, n, k, x):
    gens = []
    for j in range(n):          # image of e_j under y -> (x^T M_g y)_g
        w = 0
        for g in range(k):
            s = 0
            for i in range(n):
                if x >> i & 1: s ^= Ms[g][i] >> j & 1
            w |= s << g
        gens.append(w)
    U = {0}
    for v in gens:
        if v not in U: U |= {u ^ v for u in U}
    return U

def run(rng, k, n, trials):
    viol_i2 = viol_sc = 0; worst_i2 = worst_sc = 0.0
    for _ in range(trials):
        dens = rng.choice([0.2, 0.4, 0.6])
        Ms = [[sum((rng.random() < dens) << j for j in range(n)) for _ in range(n)] for _ in range(k)]
        bs = []; Is = []; sizes = []
        for x in range(1 << n):
            U = U_of(Ms, n, k, x)
            bs.append(1 / len(U)); sizes.append(len(U)); Is.append([1 if (1 << g) in U else 0 for g in range(k)])
        X = 1 << n; P0 = sum(bs) / X
        lhs = 1.0
        for g in range(k): lhs *= sum(bs[x] * (1 + Is[x][g]) for x in range(X)) / X
        r = lhs / P0 ** (k - 1); worst_i2 = max(worst_i2, r); viol_i2 += r > 1 + 1e-12
        Z = sum(bs); q = [b / Z for b in bs]
        Eprod = sum(q[x] * __import__('math').prod(1 + Is[x][g] for g in range(k)) for x in range(X))
        prodE = __import__('math').prod(1 + sum(q[x] * Is[x][g] for x in range(X)) for g in range(k))
        rs = prodE / Eprod; worst_sc = max(worst_sc, rs); viol_sc += rs > 1 + 1e-12
    return viol_i2, worst_i2, viol_sc, worst_sc

if __name__ == '__main__':
    rng = random.Random(1622)
    for k, n, tr in ((3, 3, 3000), (3, 4, 2000), (4, 3, 2000), (4, 4, 1500)):
        a, b, c, d = run(rng, k, n, tr)
        print('k', k, 'n', n, 'trials', tr, ': (I2) violations', a, 'max ratio', round(b, 4), '; SC violations', c, 'max ratio', round(d, 4))
