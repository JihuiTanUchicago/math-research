"""Round 1700 (R740/C1510): adversarial search for max E_K abs(Delta_K) / rho over F = (-1)^f, deg f <= D, at p = 1/2, k = 3.
Delta_K = E[F | E(K) present] - E F. Searches: (a) hill climbing over monomial sets (single-monomial starts and random starts),
(b) symmetric candidates f = sum_j c_j e_j(J) (elementary symmetric polynomials of degree <= D on an edge set J), for all J up to
isomorphism-free enumeration of small sizes. Also checks the degree-1 formula E_K abs(Delta_K) = Pr[T subset E(K)] exactly."""
import itertools, random, sys
import numpy as np

def setup(n, k):
    edges = list(itertools.combinations(range(n), 2)); m = len(edges); eid = {e: i for i, e in enumerate(edges)}
    Ks = [sum(1 << eid[e] for e in itertools.combinations(K, 2)) for K in itertools.combinations(range(n), k)]
    g = np.arange(2 ** m, dtype=np.int64)
    sel = [np.nonzero((g & K) == K)[0] for K in Ks]
    return edges, m, eid, Ks, g, sel

def stats(fbits, sel):
    F = 1.0 - 2.0 * fbits
    mu = F.mean(); d = np.array([F[s].mean() - mu for s in sel])
    return np.abs(d).mean(), abs(d.mean())

def run(n, k, D, rng, restarts, steps):
    edges, m, eid, Ks, g, sel = setup(n, k)
    rho = (k * (k - 1) / 2) / len(edges)
    monos = [sum(1 << i for i in c) for d in range(1, D + 1) for c in itertools.combinations(range(m), d)]
    cache = {mo: ((g & mo) == mo).astype(np.int8) for mo in monos}
    best = (0, 0, None)
    # degree-1 exact check
    if D == 1:
        err = 0
        for mo in monos:
            T = mo; e, a = stats(cache[mo].astype(np.int64), sel)
            pr = np.mean([(K & T) == T for K in Ks]); err = max(err, abs(e - pr))
        print('  degree-1 check: max abs(E_K abs(Delta_K) - Pr[T subset E(K)]) over single monomials = %.2e' % err)
    starts = [[mo] for mo in monos[:min(len(monos), restarts)]] + [[mo for mo in monos if rng.random() < 0.5] for _ in range(restarts)]
    for st in starts:
        cur = set(st); f = np.zeros(2 ** m, dtype=np.int8)
        for mo in cur: f ^= cache[mo]
        val, adv = stats(f.astype(np.int64), sel)
        for _ in range(steps):
            mo = rng.choice(monos); f2 = f ^ cache[mo]
            v2, a2 = stats(f2.astype(np.int64), sel)
            if v2 >= val:
                f = f2; val, adv = v2, a2; cur ^= {mo}
        if val > best[0]: best = (val, adv, sorted(cur))
    # symmetric candidates on edge sets J (random sample of J of sizes 2..8 plus structured)
    symbest = (0, 0, None)
    Js = []
    for size in range(1, min(m, 8) + 1):
        for _ in range(60): Js.append(rng.sample(range(m), size))
    for J in Js:
        for coef in itertools.product([0, 1], repeat=min(D, len(J))):
            if not any(coef): continue
            f = np.zeros(2 ** m, dtype=np.int8)
            for j, c in enumerate(coef, start=1):
                if c:
                    for sub in itertools.combinations(J, j): f ^= cache.get(sum(1 << i for i in sub), ((g & sum(1 << i for i in sub)) == sum(1 << i for i in sub)).astype(np.int8))
            v, a = stats(f.astype(np.int64), sel)
            if v > symbest[0]: symbest = (v, a, (sorted(edges[i] for i in J), coef))
    print('n=%d k=%d D=%d rho=%.4f | hill: max E|Delta|/rho = %.3f (Adv/rho %.3f, %d monomials) | symmetric: %.3f (Adv/rho %.3f) at J=%s coef=%s' % (
        n, k, D, rho, best[0] / rho, best[1] / rho, len(best[2]), symbest[0] / rho, symbest[1] / rho, symbest[2][0], symbest[2][1]))
    sys.stdout.flush()

if __name__ == '__main__':
    rng = random.Random(1700)
    for D in (1, 2, 3):
        run(6, 3, D, rng, restarts=30, steps=400)
    for D in (1, 2):
        run(7, 3, D, rng, restarts=8, steps=150)
