"""Round 1522: (i) check of Lemma INDUCED-FAMILY: for an induced family of t pairwise disjoint monomials (no monomial of P
   contains vertices of two different family members, and each pair inside a family member lies only in that member),
   sigma_h(P) >= #{l : at least two vertices of m_l in supp h}; (ii) coordinate peeling: remove the coordinate of largest
   degree (the term x_e Q_e) until F(P1) = E_h (1 - pi_0)^(sigma_h/2) < 0.1, and report the number of peeled coordinates
   for several families (N = 60)."""
import itertools, math, random, sys
sys.path.insert(0, 'experiments/s41')
from r1516_trirank import rank_bits

p = math.exp(-2)
s = 2 * p * (1 - p)
ps = p * p / (p * p + (1 - p) ** 2)
pi0 = 2 * ps * (1 - ps)


def sigma(N, mons, h):
    rows = [0] * N
    for (i, j, k) in mons:
        for a, b, c in ((i, j, k), (j, i, k), (k, i, j)):
            if h[a]:
                rows[b] ^= 1 << c
                rows[c] ^= 1 << b
    return rank_bits([rows[i] for i in range(N) if h[i]])


def F(N, mons, rng, reps=40):
    tot = 0.0
    for _ in range(reps):
        h = [rng.random() < s for _ in range(N)]
        tot += (1 - pi0) ** (sigma(N, mons, h) / 2)
    return tot / reps


def induced_family(mons):
    fam, used = [], set()
    pairs = {}
    for m in mons:
        for pr in itertools.combinations(m, 2):
            pairs.setdefault(pr, []).append(m)
    for m in mons:
        if used & set(m):
            continue
        ok = all(len(pairs[pr]) == 1 for pr in itertools.combinations(m, 2))
        if not ok:
            continue
        fam.append(m)
        used |= set(m)
    # enforce: no monomial contains vertices of two different family members
    owner = {v: l for l, m in enumerate(fam) for v in m}
    bad = set()
    for m in mons:
        ls = {owner[v] for v in m if v in owner}
        if len(ls) >= 2:
            bad |= ls
    return [fam[l] for l in range(len(fam)) if l not in bad]


if __name__ == "__main__":
    rng = random.Random(1522)
    # (i) lemma check
    viol = 0
    tests = 0
    for t in range(300):
        N = 40
        mons = [tuple(sorted(rng.sample(range(N), 3))) for _ in range(rng.choice([10, 20, 40]))]
        fam = induced_family(mons)
        h = [rng.random() < s for _ in range(N)]
        lb = sum(1 for m in fam if sum(h[v] for v in m) >= 2)
        tests += 1
        viol += sigma(N, mons, h) < lb
    print("INDUCED-FAMILY check: %d tests, violations %d" % (tests, viol))
    # (ii) coordinate peeling
    N = 60
    fams = {
        "random cubic, 60 monomials": [tuple(sorted(rng.sample(range(N), 3))) for _ in range(60)],
        "random cubic, 600 monomials": [tuple(sorted(rng.sample(range(N), 3))) for _ in range(600)],
        "x_0 times a random quadratic (300 terms)": [(0,) + tuple(sorted(rng.sample(range(1, N), 2))) for _ in range(300)],
        "L1 L2 L3, supports of size 20": [(a, b, c) for a in range(20) for b in range(20, 40) for c in range(40, 60)],
    }
    for name, mons in fams.items():
        mons = sorted(set(mons))
        cur = list(mons)
        peeled = 0
        f = F(N, cur, rng)
        while f >= 0.1 and cur:
            deg = {}
            for m in cur:
                for v in m:
                    deg[v] = deg.get(v, 0) + 1
            e = max(deg, key=deg.get)
            cur = [m for m in cur if e not in m]
            peeled += 1
            f = F(N, cur, rng) if cur else 0.0
        print("%-42s F(P) = %.3f; coordinates peeled until F < 0.1: %d; induced family size %d" % (name, F(N, mons, rng), peeled, len(induced_family(mons))), flush=True)
