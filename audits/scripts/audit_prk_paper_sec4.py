#!/usr/bin/env python3
"""Audit run 183: papers/partition_rank_hardness.tex, Sections 4 and 5 (lines 112 to 200).
Independent checks, standard library only.
 T1  gadget G_phi of Section 4.1 built from the paper text for random bounded-occurrence mixed formulas:
     3-partite, hypotheses of Lemma 2.1 (M = 3-clause edges), exact VC by dynamic programming,
     exact minUnsat by brute force; Lemma 4.5:  9n + minUnsat/3 <= VC <= 9n + minUnsat.
 T2  degenerate copy cycle of length 1 (clause Z or not Z) with adjacent nodes: hypothesis of Lemma 2.1 fails.
 T3  copy-cycle inequality minUnsat(phi) >= minUnsat(psi)/B on random small psi.
 T4  Theorem R116: number of points of V(grad f_H) over F_p equals the stratum formula, and the
     exponent of the leading term is (number of variables) - psi(H);  VC <= psi <= 2 VC.
 T5  R114: zero set of T(x,.) = union of cover subspaces: point count over F_2, F_3.
"""
import itertools, random, sys
random.seed(183)

# ---------- T1 ----------
def cyc_cost(forced):
    """min size of a vertex cover of the 18-cycle containing the set 'forced'."""
    best = 99
    for c0 in (0, 1):
        if 0 in forced and not c0: continue
        # dp over nodes 1..17: state = whether previous node is in cover
        INF = 99
        dp = {c0: c0}
        for i in range(1, 18):
            nd = {}
            for prev, val in dp.items():
                for cur in (0, 1):
                    if i in forced and not cur: continue
                    if not prev and not cur: continue
                    nd[cur] = min(nd.get(cur, INF), val + cur)
            dp = nd
        for last, val in dp.items():
            if last or c0: best = min(best, val)
    return best

def random_phi(n):
    """n variables (multiple of 3); 3-clauses partition the variables, random signs;
    2-clauses (Z_i or not Z_s(i)) for a random permutation s without fixed points."""
    assert n % 3 == 0
    vs = list(range(n)); random.shuffle(vs)
    c3 = [tuple((vs[3*j+t], random.random() < .5) for t in range(3)) for j in range(n//3)]
    while True:
        s = list(range(n)); random.shuffle(s)
        if all(s[i] != i for i in range(n)): break
    c2 = [((i, True), (s[i], False)) for i in range(n)]
    return c3, c2

def node_choices():
    cls = {}
    for i in range(18):
        cls.setdefault((i % 3, i % 2 == 0), []).append(i)
    return cls

def build(n, c3, c2):
    cls = node_choices()
    assert all(len(v) == 3 for v in cls.values())
    used = [set() for _ in range(n)]
    def pick(var, part, pos):
        cand = [i for i in cls[(part, pos)] if i not in used[var]]
        i = random.choice(cand); used[var].add(i); return (var, i)
    clause_nodes = []
    for cl in c2:
        (a, pa), (b, pb) = cl
        clause_nodes.append([pick(a, 0, pa), pick(b, 1, pb)])
    for cl in c3:
        parts = [0, 1, 2]; random.shuffle(parts)
        clause_nodes.append([pick(v, parts[t], p) for t, (v, p) in enumerate(cl)])
    return clause_nodes, used

def check_lab_hyp(n, clause_nodes, n2):
    """edges as frozensets incl. private nodes; check 3-partite, privacy hypothesis, M disjoint."""
    edges = []; part = {}
    for v in range(n):
        for i in range(18):
            part[(v, i)] = i % 3
    for v in range(n):
        for i in range(18):
            j = (i + 1) % 18
            f = ('f', v, i); part[f] = 3 - (i % 3) - (j % 3)
            edges.append(frozenset([(v, i), (v, j), f]))
    M = []
    for idx, nodes in enumerate(clause_nodes):
        if idx < n2:
            p = ('p', idx); part[p] = 2
            edges.append(frozenset(nodes + [p]))
        else:
            e = frozenset(nodes); edges.append(e); M.append(e)
    deg = {}
    for e in edges:
        assert sorted(part[x] for x in e) == [0, 1, 2], '3-partite fails'
        for x in e: deg[x] = deg.get(x, 0) + 1
    ok = len(set(edges)) == len(edges)
    for a, b in itertools.combinations(M, 2):
        if a & b: ok = False
    for e in edges:
        priv = [x for x in e if deg[x] == 1]
        if not priv and e not in M: ok = False
        for p in priv:
            rest = e - {p}
            if any(rest <= e2 for e2 in edges if e2 != e): ok = False
    return ok

def vc_minus_9n(n, clause_nodes, used):
    """exact min over covers by literal nodes of sum ex_k, DP over covered-clause bitmask."""
    nc = len(clause_nodes)
    full = (1 << nc) - 1
    INF = 10**9
    dp = {0: 0}
    for v in range(n):
        us = sorted(used[v])
        opts = []
        for r in range(len(us) + 1):
            for U in itertools.combinations(us, r):
                cost = cyc_cost(set(U)) - 9
                mask = 0
                for ci, nodes in enumerate(clause_nodes):
                    if any(x[0] == v and x[1] in U for x in nodes): mask |= 1 << ci
                opts.append((cost, mask))
        nd = {}
        for m0, val in dp.items():
            for cost, mask in opts:
                m1 = m0 | mask
                if val + cost < nd.get(m1, INF): nd[m1] = val + cost
        dp = nd
    return dp[full]

def min_unsat(n, c3, c2):
    best = 10**9
    for a in range(1 << n):
        u = 0
        for cl in list(c3) + list(c2):
            if not any(((a >> v) & 1) == (1 if p else 0) for v, p in cl): u += 1
        best = min(best, u)
    return best

def T1():
    stats = {}
    for n, reps in ((3, 150), (6, 150), (9, 60), (12, 12)):
        for _ in range(reps):
            c3, c2 = random_phi(n)
            clause_nodes, used = build(n, c3, c2)
            assert check_lab_hyp(n, clause_nodes, len(c2)), 'Lemma 2.1 hypothesis fails'
            ex = vc_minus_9n(n, clause_nodes, used)
            mu = min_unsat(n, c3, c2)
            assert mu <= 3 * ex and ex <= mu, (n, ex, mu)
            key = (n, mu, ex); stats[key] = stats.get(key, 0) + 1
    print('T1 gadget: Lemma 2.1 hypotheses hold, 3-partite; (n, minUnsat, VC - 9n): count')
    for k in sorted(stats): print('   ', k, stats[k])
    print('   VC = 9n + minUnsat in every instance:', all(k[1] == k[2] for k in stats))

def T2():
    # one variable, clause (Z or not Z) placed on the adjacent nodes c_0 (positive, part 0), c_1 (negative, part 1)
    n = 3
    c3 = [((0, True), (1, True), (2, True))]
    clause_nodes = [[(0, 0), (0, 1)], [(1, 0), (2, 1)], [(2, 0), (1, 1)], [(0, 2), (1, 6), (2, 4)]]
    # parts: (0,2): part 2 positive; (1,6): part 0 positive; (2,4): part 1 positive
    ok_adj = check_lab_hyp(n, clause_nodes, 3)
    clause_nodes[0] = [(0, 0), (0, 7)]
    ok_far = check_lab_hyp(n, clause_nodes, 3)
    print('T2 cycle of length 1, clause on adjacent nodes c_0, c_1: hypothesis of Lemma 2.1 holds:', ok_adj,
          '; on c_0, c_7:', ok_far)

def T3():
    worst = 0.0; cnt = 0
    for _ in range(400):
        nv = random.randint(2, 4); m = random.randint(2, 5)
        psi = [tuple((random.randrange(nv), random.random() < .5) for _ in range(3)) for _ in range(m)]
        occ = {}
        for ci, cl in enumerate(psi):
            for t, (v, p) in enumerate(cl): occ.setdefault(v, []).append((ci, t))
        B = max(len(o) for o in occ.values())
        copy = {}; n = 0
        for v, o in occ.items():
            for ct in o: copy[ct] = n; n += 1
        c3 = [tuple((copy[(ci, t)], p) for t, (v, p) in enumerate(cl)) for ci, cl in enumerate(psi)]
        c2 = []
        for v, o in occ.items():
            L = len(o)
            for j in range(L):
                c2.append(((copy[o[j]], True), (copy[o[(j + 1) % L]], False)))
        mu_psi = min(sum(1 for cl in psi if not any(((a >> v) & 1) == (1 if p else 0) for v, p in cl))
                     for a in range(1 << nv))
        mu_phi = min_unsat(n, c3, c2)
        assert mu_phi * B >= mu_psi and mu_phi <= mu_psi, (mu_phi, mu_psi, B)
        cnt += 1
        if mu_psi: worst = max(worst, mu_psi / mu_phi)
    print('T3 copy cycles: minUnsat(psi)/B <= minUnsat(phi) <= minUnsat(psi) on', cnt,
          'random formulas (n = 3m <= 15); largest ratio minUnsat(psi)/minUnsat(phi) seen:', worst)

# ---------- T4, T5 ----------
def random_H(k, sizes, ne):
    parts = []; nv = 0
    for s in sizes:
        parts.append(list(range(nv, nv + s))); nv += s
    allE = list(itertools.product(*parts))
    E = random.sample(allE, min(ne, len(allE)))
    return nv, [tuple(e) for e in E]

def psi_and_vc(nv, E):
    vc = 99; psi = 99; strata = []
    for S in range(1 << nv):
        if all(any((S >> v) & 1 for v in e) for e in E):
            size = bin(S).count('1')
            lone = sum(1 for v in range(nv) if (S >> v) & 1 and
                       any(sum((S >> u) & 1 for u in e) == 1 and v in e for e in E))
            vc = min(vc, size); psi = min(psi, size + lone); strata.append((size, lone))
    return vc, psi, strata

def count_sing(nv, E, p):
    ne = len(E); cnt = 0; cnt_gr = 0
    for x in itertools.product(range(p), repeat=nv):
        prods = []
        ok = True
        for e in E:
            pr = 1
            for v in e: pr = pr * x[v] % p
            if pr: ok = False; break
        if not ok: continue
        cnt_gr += 1
        # linear equations in z: for each v, sum_{e ni v} (prod_{u in e, u != v} x_u) z_e = 0
        rows = []
        for v in range(nv):
            row = [0] * ne
            for j, e in enumerate(E):
                if v in e:
                    pr = 1
                    for u in e:
                        if u != v: pr = pr * x[u] % p
                    row[j] = pr
            if any(row): rows.append(row)
        # rank mod p
        rk = 0; rows = [r[:] for r in rows]
        for c in range(ne):
            piv = next((i for i in range(rk, len(rows)) if rows[i][c]), None)
            if piv is None: continue
            rows[rk], rows[piv] = rows[piv], rows[rk]
            inv = pow(rows[rk][c], p - 2, p)
            rows[rk] = [a * inv % p for a in rows[rk]]
            for i in range(len(rows)):
                if i != rk and rows[i][c]:
                    f = rows[i][c]; rows[i] = [(a - f * b) % p for a, b in zip(rows[i], rows[rk])]
            rk += 1
        cnt += p ** (ne - rk)
    return cnt, cnt_gr

def T4T5():
    tested = 0; ratios = set()
    for _ in range(40):
        k = random.choice((2, 3))
        sizes = [random.randint(1, 2) for _ in range(k)]
        if sum(sizes) > 6: continue
        nv, E = random_H(k, sizes, random.randint(1, 4))
        vc, psi, strata = psi_and_vc(nv, E)
        assert vc <= psi <= 2 * vc
        ratios.add((vc, psi))
        for p in (2, 3):
            if p ** nv > 800: continue
            got, got_gr = count_sing(nv, E, p)
            want = sum((p - 1) ** (nv - s) * p ** (len(E) - l) for s, l in strata)
            want_gr = sum((p - 1) ** (nv - s) for s, l in strata)
            assert got == want, (E, p, got, want)
            assert got_gr == want_gr
            tested += 1
    print('T4 R116: #V(grad f_H)(F_p) = sum over covers S of (p-1)^(|V|-|S|) p^(|E|-lone(S)) in', tested,
          'cases (p = 2, 3); VC <= psi <= 2 VC; pairs (VC, psi) seen:', sorted(ratios))
    print('T5 R114: #{x: T(x,.) = 0}(F_p) = sum over covers S of (p-1)^(|V|-|S|) in the same cases')

if __name__ == '__main__':
    T1(); T2(); T3(); T4T5()
