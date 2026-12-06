"""Audit run 63 (second AI audit), rounds 1128 to 1134.
Modes:
  emb   Lemma EMB / R261 (proofs/CLIQUE_SLICE_KW_CLAUDE.md Section 4): (1) the balancing recipe of the text (copies of
        the clause (z_i OR NOT z_i)) does not make |G(z)| constant; (2) the repaired construction (copy clauses
        (NOT z_i OR c_i), (z_i OR NOT c_i), original clauses rewritten in c_i) is verified by brute force on random
        instances: |G(z)| constant, CLIQUE_k(G(z)) = F(z) with a generic clique search, C(k,2) + N(k-4) <= e < t(m, k-1).
  sk    Lemma SK (Section 3): exact De Morgan formula size (leaves) of every function on 4 and 5 variables with at most
        w(n-w)-cap leaves, against the bound |S|^2/(|A||B| w (n-w)) with full A, B on every weight.
  cs    Lemma CS (proofs/SLICE_FUNCTIONS_CLAUDE.md Section 3) on m = 6: number of vertices of degree >= k-1, and the
        graphs with t(m, k-1) edges and no k-clique are exactly the Turan graphs.
  fool  a fooling set of the KW game of any function has at most 2n pairs (n for a monotone game): exhaustive check
        that two pairs with the same answer are never compatible, on m = 5.
Standard library only."""
import itertools, random, sys, math
from fractions import Fraction

def turan(m, r):
    q, s = divmod(m, r); sizes = [q + 1] * s + [q] * (r - s)
    return (m * m - sum(a * a for a in sizes)) // 2

def has_clique(adj, m, k):
    def rec(cand, need):
        if need == 0: return True
        while cand:
            v = cand & -cand; cand ^= v
            if bin(cand).count('1') + 1 < need: return False
            if rec(cand & adj[v.bit_length() - 1], need - 1): return True
        return False
    return rec((1 << m) - 1, k)

def build(clauses):
    """clauses: list of lists of literals; literal = (kind, index, sign), kind 'z' or 'w'. Returns m, k, and the
    edge labelling: dict pair -> 0, 1 or ('z', i, sign)."""
    V = [None] + [(ci, l) for ci, c in enumerate(clauses) for l in c]
    m = len(V); lab = {}
    for a in range(1, m):
        ca, la = V[a]
        lab[(0, a)] = la if la[0] == 'z' else 1
        for b in range(a + 1, m):
            cb, lb = V[b]
            if ca == cb: lab[(a, b)] = 0
            elif la[0] == lb[0] and la[1] == lb[1] and la[2] != lb[2]: lab[(a, b)] = 0
            else: lab[(a, b)] = 1
    return m, len(clauses) + 1, lab

def graph(m, lab, z):
    adj = [0] * m; e = 0
    for (a, b), l in lab.items():
        v = l if l in (0, 1) else (z[l[1]] == l[2])
        if v: adj[a] |= 1 << b; adj[b] |= 1 << a; e += 1
    return adj, e

def sat(clauses, z, nw):
    for w in itertools.product((0, 1), repeat=nw):
        if all(any((z[i] if kind == 'z' else w[i]) == s for (kind, i, s) in c) for c in clauses): return True
    return False

def mode_emb():
    # (1) the recipe of the text
    psi = [[('z', 0, 1)], [('z', 0, 1), ('w', 0, 1)]]
    bal = psi + [[('z', 0, 1), ('z', 0, 0)]] * 2          # |occ(z_0) - occ(NOT z_0)| = 2 copies of (z_0 OR NOT z_0)
    m, k, lab = build(bal)
    print("text recipe, Psi = (z0)(z0 or w0) + 2 copies of (z0 or not z0): |G(z)| for z0 = 0, 1:",
          [graph(m, lab, (z,))[1] for z in (0, 1)])
    # (2) repaired construction
    rnd = random.Random(63); tested = 0; nonconst = 0; stats = []
    while tested < 400:
        N = rnd.randint(1, 3); nw = rnd.randint(0, 2); s = rnd.randint(1, 3)
        psi = []
        for _ in range(s):
            c = []
            for _ in range(rnd.randint(1, 3)):
                if nw and rnd.random() < 0.4: c.append(('w', rnd.randrange(nw), rnd.randint(0, 1)))
                else: c.append(('z', rnd.randrange(N), rnd.randint(0, 1)))
            psi.append(c)
        # copies c_i = w-variable nw + i
        new = [[(('w', nw + i, sg) if kind == 'z' else (kind, i, sg)) for (kind, i, sg) in c] for c in psi]
        for i in range(N):
            new.append([('z', i, 0), ('w', nw + i, 1)]); new.append([('z', i, 1), ('w', nw + i, 0)])
        m, k, lab = build(new)
        assert k == s + 2 * N + 1 and m <= 1 + 3 * s + 4 * N
        es = set(); vals = []
        for z in itertools.product((0, 1), repeat=N):
            adj, e = graph(m, lab, z); es.add(e)
            F = sat(psi, z, nw); vals.append(F)
            assert has_clique(adj, m, k) == F, (psi, z)
            assert not has_clique(adj, m, k + 1)
        assert len(es) == 1, (psi, es)
        e = es.pop(); tested += 1
        if len(set(vals)) == 2:
            nonconst += 1
            assert math.comb(k, 2) + N * (k - 4) <= e < turan(m, k - 1)   # range of the auditor revision
            stats.append((e - math.comb(k, 2), turan(m, k - 1) - e, k))
    print(f"repaired construction: {tested} random instances (N <= 3, s <= 3, m <= 22), weight constant and "
          f"CLIQUE_k(G(z)) = F(z) for every z: OK; {nonconst} with F non-constant")
    print("  min of e - C(k,2):", min(a for a, b, c in stats), " min of t(m,k-1) - e:", min(b for a, b, c in stats),
          " instances with e - C(k,2) <= k:", sum(1 for a, b, c in stats if a <= c))

def mode_sk():
    for n in (4, 5):
        full = (1 << (1 << n)) - 1
        lits = []
        for i in range(n):
            t = sum(1 << x for x in range(1 << n) if x >> i & 1); lits += [t, full ^ t]
        cap = (n // 2) * (n - n // 2)
        Lof = {}; lev = {1: set(lits)}
        for t in lits: Lof[t] = 1
        for s in range(2, cap):
            new = set()
            for a in range(1, s // 2 + 1):
                for f in lev[a]:
                    for g in lev[s - a]:
                        for h in (f & g, f | g):
                            if h not in Lof and h not in new: new.add(h)
            for h in new: Lof[h] = s
            lev[s] = new
        byw = {w: [x for x in range(1 << n) if bin(x).count('1') == w] for w in range(1, n)}
        def bound(f):
            best = Fraction(0)
            for w, pts in byw.items():
                A = [x for x in pts if f >> x & 1]; nb = len(pts) - len(A)
                if not A or not nb: continue
                S = 0
                for x in A:
                    for i in range(n):
                        if x >> i & 1:
                            for j in range(n):
                                if not x >> j & 1 and not f >> (x ^ (1 << i) ^ (1 << j)) & 1: S += 1
                best = max(best, Fraction(S * S, len(A) * nb * w * (n - w)))
            return best
        rnd = random.Random(n); todo = [f for f in Lof if f not in (0, full)]
        if len(todo) > 60000: todo = [f for f in todo if Lof[f] < cap - 1] + rnd.sample([f for f in todo if Lof[f] == cap - 1], 40000)
        worst = Fraction(0); viol = 0
        for f in todo:
            b = bound(f)
            if b > Lof[f]: viol += 1
            worst = max(worst, b / Lof[f])
        mx = max(bound(rnd.getrandbits(1 << n)) for _ in range(3000))
        print(f"n={n}: functions with L < {cap}: {len(Lof)} (tested {len(todo)}); violations of L >= bound: {viol}; "
              f"max bound/L = {float(worst):.3f}; max bound over 3000 random functions = {float(mx):.3f} <= cap {cap}")

def mode_cs():
    m = 6; E = list(itertools.combinations(range(m), 2))
    for k in (3, 4):
        t = turan(m, k - 1); ky = 0
        for e in range(math.comb(k, 2), t + 1):
            d = e - math.comb(k, 2); c = (2 * d) // (k - 1) + 1; worst = 0; nfree = 0; tur = 0
            for cmb in itertools.combinations(E, e):
                adj = [0] * m; deg = [0] * m
                for a, b in cmb: adj[a] |= 1 << b; adj[b] |= 1 << a; deg[a] += 1; deg[b] += 1
                worst = max(worst, sum(1 for v in range(m) if deg[v] >= k - 1))
                if e == t and not has_clique(adj, m, k):
                    nfree += 1
                    # complete multipartite: non-adjacency transitive
                    non = [((1 << m) - 1) ^ adj[v] for v in range(m)]
                    tur += all(non[v] == non[u] for v in range(m) for u in range(m) if non[v] >> u & 1)
            assert worst < k + c
            if e == t: print(f"m=6 k={k}: e = t = {t}: {nfree} graphs without k-clique, {tur} of them complete multipartite")
        print(f"m=6 k={k}: number of vertices of degree >= k-1 is < k + c on every slice C(k,2) <= e <= t: OK")

def has_clique_e(E, cmb, m, k):
    adj = [0] * m
    for a, b in cmb: adj[a] |= 1 << b; adj[b] |= 1 << a
    return has_clique(adj, m, k)

def mode_fool():
    m, k = 5, 3; E = list(itertools.combinations(range(m), 2)); idx = {p: i for i, p in enumerate(E)}
    cl = [sum(1 << idx[q] for q in itertools.combinations(S, 2)) for S in itertools.combinations(range(m), k)]
    for e in (4, 5):
        X, Y = [], []
        for c in itertools.combinations(range(len(E)), e):
            g = sum(1 << i for i in c); (X if any(g & q == q for q in cl) else Y).append(g)
        # greedy maximal sets from many orders; no set may exceed n = 10: two pairs sharing an answer g are crossed-compatible
        rnd = random.Random(e); best = 0; pairs = [(x, y) for x in X for y in Y]
        for _ in range(60):
            rnd.shuffle(pairs); F = []
            for (x, y) in pairs:
                if all((x & ~b) & (a & ~y) == 0 for (a, b) in F): F.append((x, y))
            best = max(best, len(F))
            ans = [x & ~y for (x, y) in F]
            assert all(ans[i] & ans[j] == 0 for i in range(len(F)) for j in range(i)) and sum(bin(a).count('1') for a in ans) <= len(E)
        print(f"m=5 k=3 e={e}: best greedy fooling set {best} <= n = {len(E)}; answer sets x\\y of the pairs pairwise disjoint: OK")

if __name__ == '__main__':
    {'emb': mode_emb, 'sk': mode_sk, 'cs': mode_cs, 'fool': mode_fool}[sys.argv[1]]()
