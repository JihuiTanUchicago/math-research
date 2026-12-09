"""Round 1634 (R675): DET-FORM in general degree D, exact check.
Statement: let P be a polynomial over F2 in variables z_1..z_n of degree at most D, h_1..h_(D-2) in F2^n,
g = D_(h_1) ... D_(h_(D-2)) P with D_h f(z) = f(z + h) + f(z). For e != f the coefficient of z_e z_f in g is
  sum over degree-D monomials m of P with e, f in m of det[h_j(i)] (i in m - {e, f}, j = 1..D-2).
Check: g by the subset sum g(z) = sum over T subset [D-2] of P(z + sum_(j in T) h_j); the coefficient by Moebius
inversion on {e, f}; det over F2 by elimination. All D = 2..6, random P with all degrees up to D, n = D + 2."""
import random, itertools

def det2(M):
    M = [r[:] for r in M]; n = len(M)
    for c in range(n):
        p = next((i for i in range(c, n) if M[i][c]), None)
        if p is None: return 0
        M[c], M[p] = M[p], M[c]
        for i in range(c + 1, n):
            if M[i][c]: M[i] = [a ^ b for a, b in zip(M[i], M[c])]
    return 1

def evalP(mons, z):
    s = 0
    for m in mons:
        if all(z >> i & 1 for i in m): s ^= 1
    return s

def check(D, rng, trials):
    n = D + 2; bad = 0
    for _ in range(trials):
        mons = [m for k in range(D + 1) for m in itertools.combinations(range(n), k) if rng.random() < 0.3]
        H = [rng.randrange(1 << n) for _ in range(D - 2)]
        def g(z):
            s = 0
            for k in range(len(H) + 1):
                for T in itertools.combinations(H, k):
                    w = z
                    for h in T: w ^= h
                    s ^= evalP(mons, w)
            return s
        for e, f in itertools.combinations(range(n), 2):
            coef = g(0) ^ g(1 << e) ^ g(1 << f) ^ g((1 << e) | (1 << f))
            pred = 0
            for m in mons:
                if len(m) == D and e in m and f in m:
                    rest = [i for i in m if i not in (e, f)]
                    pred ^= det2([[H[j] >> i & 1 for j in range(D - 2)] for i in rest]) if rest else 1
            if coef != pred: bad += 1
    return bad

def _main():
    rng = random.Random(1634)
    for D in range(2, 7):
        print('D', D, 'mismatches', check(D, rng, 40 if D < 6 else 15))

if __name__ == '__main__':
    _main()
