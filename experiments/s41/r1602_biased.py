"""Round 1602 (R645) exact checks.
(a) PIVOT bound: for a subspace V of F2^n of codimension r and X with iid Bernoulli(p) coordinates (p <= 1/2),
    P(X in V) <= (1 - p)^r. Exhaustive over random V (n <= 8).
(b) Biased apex factorization: with nA(x0), nB(x0) iid Bernoulli(p), P(all x0, g: nA^T T^x0_g nB = 0)
    = prod over x0 of P_p(T^x0(nA, nB, .) = 0) and each factor <= E_(nA) (1-p)^(rank of the matrix (nA^T T_g)_g).
(c) TWO-TYPES: if |Delta| > (largest type class) then Delta has two distinct types; exhaustive over small type maps."""
import random, itertools
from r1594_apexfactor import rank2

def check_a(seed):
    rng = random.Random(seed); bad = 0
    for _ in range(200):
        n = rng.randint(2, 8); k = rng.randint(1, n)
        A = [rng.randrange(1 << n) for _ in range(k)]  # V = {x : A x = 0}
        r = rank2(A, n)
        for p in (0.1, 0.3, 0.5):
            P = 0.0
            for x in range(1 << n):
                if all(bin(a & x).count('1') % 2 == 0 for a in A):
                    w = bin(x).count('1'); P += p ** w * (1 - p) ** (n - w)
            if P > (1 - p) ** r + 1e-12: bad += 1
    return bad

def check_b(seed):
    rng = random.Random(seed); bad = 0
    for _ in range(10):
        na, nb, ng, nx = 3, 3, 2, 2; p = rng.choice([0.2, 0.35])
        T = [[[[rng.randint(0, 1) for _ in range(ng)] for _ in range(nb)] for _ in range(na)] for _ in range(nx)]
        def wt(bits, n):
            w = bin(bits).count('1'); return p ** w * (1 - p) ** (n - w)
        # direct
        tot = 0.0
        for bits in range(1 << (nx * (na + nb))):
            ok = True; pr = 1.0
            for x0 in range(nx):
                off = x0 * (na + nb); u = (bits >> off) & 7; v = (bits >> (off + na)) & 7
                pr *= wt(u, na) * wt(v, nb)
                for g in range(ng):
                    s = 0
                    for a in range(na):
                        for b in range(nb):
                            s ^= (u >> a & 1) & (v >> b & 1) & T[x0][a][b][g]
                    if s: ok = False
            if ok: tot += pr
        prod = 1.0; bound = 1.0
        for x0 in range(nx):
            f = 0.0; bd = 0.0
            for u in range(1 << na):
                rows = []
                for g in range(ng):
                    r = 0
                    for b in range(nb):
                        s = 0
                        for a in range(na):
                            s ^= (u >> a & 1) & T[x0][a][b][g]
                        r |= s << b
                    rows.append(r)
                rk = rank2(rows, nb)
                bd += wt(u, na) * (1 - p) ** rk
                for v in range(1 << nb):
                    if all(bin(rw & v).count('1') % 2 == 0 for rw in rows): f += wt(u, na) * wt(v, nb)
            prod *= f; bound *= bd
        if abs(tot - prod) > 1e-12 or prod > bound + 1e-12: bad += 1
    return bad

def check_c():
    bad = 0
    for n in range(1, 8):
        for types in itertools.product(range(3), repeat=n):
            big = max(types.count(t) for t in range(3))
            for D in range(1, 1 << n):
                members = [types[i] for i in range(n) if D >> i & 1]
                if len(members) > big and len(set(members)) < 2: bad += 1
    return bad

if __name__ == '__main__':
    print('(a) pivot bound violations', check_a(1602))
    print('(b) biased factorization / bound failures', check_b(7))
    print('(c) two-types failures', check_c())
