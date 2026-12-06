#!/usr/bin/env python3
"""Audit run 75: Sections 74 to 78 of proofs/MILESTONE_B_FILTERS_CLAUDE.md (R288 to R291).
Standard library only.  Modes:
  sfv  : Lemma SFV (b).  Sunflower with triangle core (c0,c1,c2); petal i = vertex z joined to c0 and c1;
         EVERY other vertex is a single-vertex petal joined to c1 and c2 (variant 'two') or to c2 only
         (variant 'one').  Balanced random labels, blob size B.  Exact planted / host ratio of the creation
         probability of the position j = (c0, z), against rho_pet = max over core labellings of the
         conditional ratio (the quantity of r1219).  Host creations are taken in pivotal form (no 1 - p).
  lw   : Lemma LW (b).  E = [uv and uz] or OR over all pairs xy outside {u,v,z}; j = uv.  Exact ratio
         E[w'' cr_j | planted] / E[w'' cr_j | host] against E[cr_j | planted] / E[cr_j | host].
  conc : checks (1-(1-a)^s)/(1-(1-b)^s) <= max(1, a/b) and the multi-petal version on random inputs.
"""
import sys, random
def proot(p):
    for g in range(2, p):
        x, o = g, 1
        while x != 1: x = x * g % p; o += 1
        if o == p - 1: return g
def host(p, d):
    g = proot(p)
    c0 = set(pow(g, d * i, p) for i in range((p - 1) // d))
    S = set(range(1, p)) - c0
    A = [[1 if (y - x) % p in S else 0 for y in range(p)] for x in range(p)]
    return A, sorted(S), sorted(c0)
def sfv(p, d, p1, B, variant):
    A, E, Nn = host(p, d); N = p
    q = p1 * p1 if variant == 'two' else p1
    def good(t, y, x2): return A[t][y] * A[t][x2] if variant == 'two' else A[t][x2]
    # rho_pet as in r1219: core labels c0 -> 0, c1 -> y
    rhos = []
    for y in E:
        if sum(A[0][t] * A[y][t] for t in range(N)) == 0: continue
        nm = sum(A[x][y] for x in Nn) / len(Nn); dn = sum(A[x][y] for x in E if x != y) / (len(E) - 1)
        rhos.append(nm / dn)
    # exact ratio.  weight of a core labelling (0, y, x2): balanced multiplicities are equal for distinct labels
    cores = [(y, x2) for y in E for x2 in E if A[y][x2]]
    Wsize = {c: sum(good(t, c[0], c[1]) for t in range(N)) for c in cores}
    wmin = min(Wsize.values())
    num = den = 0.0; num0 = den0 = 0.0; best = 0.0
    for (y, x2) in cores:
        base = (1 - q) ** (B * (Wsize[(y, x2)] - wmin))     # common factor of F (relative)
        cn = cd = cn0 = cd0 = 0.0
        for t in range(N):
            if t == 0 or not A[t][y]: continue             # z needs the edge to c1; same blob as c0: neither type
            mu = B - (1 if t in (y, x2) else 0)             # balanced labels: remaining vertices with label t
            # petals among the other vertices with a good label: B|W| - [0 good] - [t good] (y, x2 are not good)
            f = (1 - q) ** (-good(t, y, x2))
            if A[0][t]: cd += mu * f; cd0 += mu
            else:       cn += mu * f; cn0 += mu
        num += base * cn; den += base * cd; num0 += base * cn0; den0 += base * cd0
        if cd > 0: best = max(best, (cn / cd) * len(E) / len(Nn))
    norm = len(E) / len(Nn)                                  # n_H / n_pl
    return max(rhos), num / den * norm, num0 / den0 * norm, best
def lw(p, d, pp, B):
    A, E, Nn = host(p, d); N = p
    # labels: u -> 0, v -> a, z -> b.  cr_j = pp [0 ~ b].  w'' = (1-pp)^(#host pairs outside {u,v,z})
    # #host pairs outside = e(H) B^2 - 3 deg B + #host pairs among (u,v,z)  (exact, balanced labels)
    sn = sd = cn = cd = 0.0
    for a in range(N):
        for b in range(N):
            if not A[0][b]: continue
            mult = (B - (1 if a == 0 else 0)) * (B - (1 if b == 0 else 0) - (1 if b == a else 0))
            inner = A[0][a] + A[0][b] + A[a][b]
            f = (1 - pp) ** inner
            if a != 0 and not A[0][a]: sn += mult * f; cn += mult
            elif A[0][a]:              sd += mult * f; cd += mult
    return (sn / sd) / (cn / cd), (cn / cd) * len(E) / len(Nn)
def conc(trials=200000):
    random.seed(1); worst = 0.0
    for _ in range(trials):
        s = random.randint(1, 40); rho = 1 + random.random() * 3
        b = [random.random() / rho for _ in range(s)]
        a = [x * rho * random.random() for x in b]          # a_i <= rho b_i
        Ga = 1.0; Gb = 1.0
        for x in a: Ga *= 1 - x
        for x in b: Gb *= 1 - x
        if 1 - Gb > 1e-12: worst = max(worst, (1 - Ga) / (1 - Gb) / rho)
    return worst
if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'sfv':
        for (p, d) in [(61, 6), (89, 4), (97, 6), (109, 6)]:
            for variant in ('two', 'one'):
                for B in (20, 2000):
                    r, true, canc, best = sfv(p, d, 0.6, B, variant)
                    print(f"p={p} d={d} variant={variant} B={B}: rho_pet(max over cores)={r:.4f}  "
                          f"exact ratio={true:.4f}  ratio if F cancelled={canc:.4f}  max over cores of exact conditional ratio={best:.4f}")
    elif mode == 'lw':
        for (p, d) in [(61, 6), (97, 6)]:
            for B in (5, 50, 5000):
                r, c = lw(p, d, 0.5, B)
                print(f"p={p} d={d} B={B}: [E w'' cr | planted]/[E w'' cr | host] divided by the cr ratio = {r:.4f} (claimed 1 + O(1/m)); cr ratio = {c:.4f}")
    elif mode == 'conc':
        print("max of G(a)/(rho G(b)) over random a <= rho b:", conc())

def sfv_conc(p, d, p1, n):
    """Mode sfvc.  Limit B -> infinity of the following sunflower: triangle core (c0,c1,c2); petal i = z joined to
    c0, c1; three families of n single-vertex petals joined to (c0,c1), (c0,c2), (c1,c2); every remaining vertex is
    a single-edge petal joined to c2.  Labels of the finitely many named vertices are iid uniform in the limit;
    given them the number of satisfied-compatible single-edge petals is deterministic.  Returns rho_pet and the
    exact limiting planted / host ratio (pivotal form) of the creation probability of j = (c0, z)."""
    A, E, Nn = host(p, d); N = p; q2 = p1 * p1
    rho = max((sum(A[x][y] for x in Nn) / len(Nn)) / (sum(A[x][y] for x in E if x != y) / (len(E) - 1)) for y in E)
    rows = []
    for y in E:
        for x2 in E:
            if not A[y][x2]: continue
            lg = 0.0
            from math import log
            for (c, e) in ((0, y), (0, x2), (y, x2)):
                mean = sum((1 - q2 * A[a][c] * A[a][e]) * (1 - p1) ** (-A[a][x2]) for a in range(N)) / N
                lg += n * log(mean)
            cn = cd = 0.0
            for t in range(1, N):
                if not A[t][y]: continue
                f = (1 - p1) ** (-A[t][x2])
                if A[0][t]: cd += f
                else: cn += f
            rows.append((lg, cn, cd))
    mx = max(r[0] for r in rows)
    from math import exp
    num = sum(exp(r[0] - mx) * r[1] for r in rows); den = sum(exp(r[0] - mx) * r[2] for r in rows)
    return rho, num / den * len(E) / len(Nn)
if __name__ == '__main__' and sys.argv[1] == 'sfvc':
    for (p, d) in [(61, 6), (89, 4), (97, 6), (109, 6)]:
        for n in (0, 200, 1000, 5000):
            r, c = sfv_conc(p, d, 0.6, n)
            print(f"p={p} d={d} n={n}: rho_pet={r:.4f}  limiting exact ratio at j=(c0,z): {c:.4f}")

def core_mode(p, d):
    """Mode core.  Lemma SFV (c) with s = 1: triangle core, j = (c0, c1), one single-vertex petal joined to
    (c0, c1) [variant A] or to (c0, c2) [variant B].  Exact iid-label ratio against C_pat(K) * max(1, rho_cod)
    with rho_cod the ratio of AVERAGE codegrees (the quantity printed by r1219) and with the worst-case ratio."""
    A, E, Nn = host(p, d); N = p
    cod = [sum(A[0][t] * A[x][t] for t in range(N)) for x in range(N)]
    cn = sum(cod[x] for x in Nn) / len(Nn); ce = sum(cod[x] for x in E) / len(E)
    cpat = cn / ce; avg = max(1, cn / ce); wc = max(1, max(cod[x] for x in Nn) / min(cod[x] for x in E))
    RA = (sum(cod[y] ** 2 for y in Nn) / len(Nn)) / (sum(cod[y] ** 2 for y in E) / len(E))
    def sB(S): return sum(cod[x2] for y in S for x2 in range(N) if A[0][x2] and A[y][x2]) / len(S)
    RB = sB(Nn) / sB(E)
    return cpat, avg, wc, RA, RB
if __name__ == '__main__' and sys.argv[1] == 'core':
    for (p, d) in [(61, 6), (89, 4), (97, 6), (109, 6), (233, 4)]:
        cpat, avg, wc, RA, RB = core_mode(p, d)
        print(f"p={p} d={d}: C_pat(K)={cpat:.4f}; bound with average rho_cod={cpat*avg:.4f}; with worst-case rho_cod={cpat*wc:.4f}; "
              f"exact ratio, petal on (c0,c1): {RA:.4f}; petal on (c0,c2): {RB:.4f}")
