"""Round 1635 (R676): the R647 flattening entry from DET-FORM, checked from the clique parity polynomial itself.
Multipartite instance: parts P1..Ps of size m, free variables = all edges between distinct parts, edges inside parts
fixed to random values. P = sum over s-sets of the product of their edge indicators (mod 2), a polynomial in the free
edges. Directions h_1..h_d0 (d0 = C(s,2) - 2) uniform. Entry F[(p1 p3), (p2 p4)] = coefficient of z_(p1p3) z_(p2p4) in
D_h1 ... D_hd0 P, computed by Moebius inversion from evaluations (subset sums over the 2^d0 direction sums), versus
  sum over tau in P5 x ... x Ps of det[h(p1p2), h(p1p4), h(p3p2), h(p3p4), A_tau],
A_tau = the rows h(p_i v_t) (i = 1..4) and h(v_t v_t1). Cases: s = 4, m = 2; s = 5, m = 2; s = 6, m = 1."""
import random, itertools, sys
sys.path.insert(0, '.')
from r1634_detform import det2

def run(s, m, rng, trials):
    n = s * m; part = [v // m for v in range(n)]
    pairs = [(a, b) for a in range(n) for b in range(a + 1, n)]
    free = [e for e in pairs if part[e[0]] != part[e[1]]]; idx = {e: i for i, e in enumerate(free)}
    D = s * (s - 1) // 2; d0 = D - 2
    S_sets = list(itertools.combinations(range(n), s))
    bad = 0; tot = 0
    for _ in range(trials):
        fixed = {e: rng.randrange(2) for e in pairs if e not in idx}
        H = [rng.randrange(1 << len(free)) for _ in range(d0)]
        def P(z):
            t = 0
            for Sset in S_sets:
                ok = 1
                for a, b in itertools.combinations(Sset, 2):
                    e = (a, b)
                    x = (z >> idx[e] & 1) if e in idx else fixed[e]
                    if not x: ok = 0; break
                t ^= ok
            return t
        sums = [0]
        for h in H: sums = sums + [x ^ h for x in sums]
        def g(z):
            r = 0
            for w in sums: r ^= P(z ^ w)
            return r
        hv = lambda e: [H[j] >> idx[e] & 1 for j in range(d0)]
        E = lambda a, b: (min(a, b), max(a, b))
        P1, P2, P3, P4 = [list(range(i * m, i * m + m)) for i in range(4)]
        apex = [list(range(t * m, t * m + m)) for t in range(4, s)]
        for p1, p3, p2, p4 in itertools.product(P1, P3, P2, P4):
            e, f = idx[E(p1, p3)], idx[E(p2, p4)]
            coef = g(0) ^ g(1 << e) ^ g(1 << f) ^ g((1 << e) | (1 << f))
            pred = 0
            for tau in itertools.product(*apex):
                rows = [hv(E(p1, p2)), hv(E(p1, p4)), hv(E(p3, p2)), hv(E(p3, p4))]
                for v in tau:
                    for p in (p1, p2, p3, p4): rows.append(hv(E(p, v)))
                for a, b in itertools.combinations(tau, 2): rows.append(hv(E(a, b)))
                pred ^= det2(rows)
            tot += 1
            if coef != pred: bad += 1
    return tot, bad

def _main():
    rng = random.Random(1635)
    for s, m, tr in ((4, 2, 6), (5, 2, 2), (6, 1, 6)):
        tot, bad = run(s, m, rng, tr)
        print('s', s, 'm', m, 'entries', tot, 'mismatches', bad, flush=True)

if __name__ == '__main__':
    _main()
