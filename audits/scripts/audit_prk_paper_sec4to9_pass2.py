#!/usr/bin/env python3
"""Second AI audit, run 341 (2026-12-21): papers/partition_rank_hardness.tex, Sections 4 to 9, pass 2.

Python 3 standard library only.  Written from the statements of the paper, not from the author's scripts and
not from audits/scripts/audit_prk_paper_sec4.py (pass 1).

T1  Gap lemma of Section 4.1 on instances with PLANTED minUnsat >= 2 (pass 1 had none):
    exact VC(G_phi) against exact minUnsat(phi).  Tests the sharper statement VC = 9n + minUnsat.
T2  Theorem R098 (and R099 with d = 4), the degeneration step, over F_2:
    for a subspace W on which the form f vanishes as a polynomial, the trilinear form vanishes on
    A x B x C, where A + B + C is the graded limit of W (all orderings of the weights).
    Exhaustive for 2 x 2 x 2 (all 256 tensors, all 2825 subspaces of F_2^6); consequence str_F = sr_F.
    Random planted pairs (W, f) for 3 x 3 x 3 and 2 x 2 x 2 x 2.
T3  Fullness statement of Section 7 for <3> over F_2: every way of writing <3> as a sum of three
    slice-rank-one terms (all assignments of legs) has leg vectors forming bases of coordinate subspaces
    F^{J_1}, F^{J_2}, F^{J_3} with J_1, J_2, J_3 a partition of {0, 1, 2}.
"""
import itertools, random, sys, time

random.seed(341)

# ----------------------------------------------------------------------------------------------------------
# T1
# ----------------------------------------------------------------------------------------------------------

def copy_cycle_formula(psi):
    """psi: list of 3-clauses, each a list of 3 literals (var, sign) with sign True = positive.
    Returns (n, three, two): copy variables 0..n-1, 3-clauses and 2-clauses as lists of (var, sign)."""
    occ = {}
    three = []
    n = 0
    for cl in psi:
        new = []
        for (v, s) in cl:
            occ.setdefault(v, []).append(n)
            new.append((n, s))
            n += 1
        three.append(new)
    two = []
    for v, copies in occ.items():
        m = len(copies)
        if m == 1:
            # the paper's alternative for a cycle of length one: clause (Z or not Z)
            two.append([(copies[0], True), (copies[0], False)])
            continue
        for i in range(m):
            two.append([(copies[i], True), (copies[(i + 1) % m], False)])
    return n, three, two

def random_mixed(n):
    """a random bounded-occurrence mixed formula that is NOT a copy-cycle formula: n/3 3-clauses on a random
    partition, 2-clauses along a random union of cycles, random polarities."""
    vs = list(range(n)); random.shuffle(vs)
    three = [[(vs[3 * i + j], random.random() < 0.5) for j in range(3)] for i in range(n // 3)]
    ws = list(range(n)); random.shuffle(ws)
    two = []
    i = 0
    while i < n:
        L = random.randint(2, max(2, min(5, n - i)))
        if n - i - L == 1:
            L += 1
        cyc = ws[i:i + L]; i += L
        for j in range(len(cyc)):
            two.append([(cyc[j], random.random() < 0.5), (cyc[(j + 1) % len(cyc)], random.random() < 0.5)])
    return n, three, two

def min_unsat(n, clauses):
    pm = []
    for cl in clauses:
        p = q = 0
        for (v, s) in cl:
            if s: p |= 1 << v
            else: q |= 1 << v
        pm.append((p, q))
    full = (1 << n) - 1
    best = len(pm) + 1
    for a in range(1 << n):
        na = full ^ a
        u = 0
        for (p, q) in pm:
            if not (a & p) and not (na & q):
                u += 1
                if u >= best: break
        if u < best:
            best = u
            if best == 0: break
    return best

def cycle_cover_min(forced):
    """least size of a vertex cover of the 18-cycle containing the set 'forced' (DP, both states of c_0)."""
    best = 99
    for first in (0, 1):
        if 0 in forced and not first: continue
        INF = 99
        prev = {first: first}
        for i in range(1, 18):
            cur = {}
            for st, cost in prev.items():
                for x in (0, 1):
                    if i in forced and not x: continue
                    if not st and not x: continue
                    c = cost + x
                    if c < cur.get(x, INF): cur[x] = c
            prev = cur
        for st, cost in prev.items():
            if st or first:
                best = min(best, cost)
    return best

def cycle_cover_min_brute(forced):
    fm = sum(1 << i for i in forced)
    best = 99
    for c in range(1 << 18):
        if c & fm != fm: continue
        if (c | (c >> 1) | ((c & 1) << 17)) & ((1 << 18) - 1) != (1 << 18) - 1: continue
        best = min(best, bin(c).count('1'))
    return best

def build_gadget(n, three, two):
    """place the occurrences on literal nodes: node i of a variable is in part i mod 3, positive iff i even.
    Returns per variable the list of used nodes, and the clause edges as lists of (var, node)."""
    used = [[] for _ in range(n)]
    edges = []
    for cl in three + two:
        e = []
        for part, (v, s) in enumerate(cl):
            cands = [i for i in range(18) if i % 3 == part and (i % 2 == 0) == s and i not in used[v]]
            # a 2-clause on two nodes of the same gadget: non-adjacent nodes (auditor parenthesis of run 183)
            same = [i0 for (v0, i0) in e if v0 == v]
            cands = [i for i in cands if all((i - j) % 18 not in (1, 17) for j in same)]
            i = cands[0]
            used[v].append(i)
            e.append((v, i))
        edges.append(e)
    return used, edges

def exact_vc(n, used, edges):
    """exact vertex cover number of G_phi.  Private vertices are replaced by another vertex of their edge
    (never worse), so a cover is a set of literal nodes; it is a cover iff its trace on every gadget covers
    the 18-cycle and every clause edge contains a chosen node.  For each gadget the trace on the used nodes
    is a set U_k and the cheapest completion costs g_k(U_k) (DP on the cycle).  The minimum over all (U_k)
    is found by iterative deepening on the budget VC - 9n, exhaustive depth-first search over the gadgets."""
    opts = []
    for k in range(n):
        o = []
        for r in range(len(used[k]) + 1):
            for U in itertools.combinations(used[k], r):
                o.append((cycle_cover_min(set(U)) - 9, frozenset(U)))
        # keep the non-dominated options
        nd = [(c, U) for (c, U) in o if not any((c2 <= c and U < U2) or (c2 < c and U <= U2) for (c2, U2) in o)]
        nd.sort(key=lambda t: t[0])
        opts.append(nd)
    last = [max(v for (v, _) in e) for e in edges]
    by_last = [[] for _ in range(n)]
    for e, l in zip(edges, last):
        by_last[l].append(e)
    chosen = [None] * n
    def dfs(k, budget):
        if k == n:
            return True
        for (c, U) in opts[k]:
            if c > budget: break
            chosen[k] = U
            if all(any(i in chosen[v] for (v, i) in e) for e in by_last[k]):
                if dfs(k + 1, budget - c):
                    return True
        chosen[k] = None
        return False
    b = 0
    while not dfs(0, b):
        b += 1
    return 9 * n + b

def t1():
    t0 = time.time()
    # g_k by DP against brute force over all 2^18 subsets, a few forced sets
    for forced in [set(), {0}, {0, 3}, {0, 7}, {1, 4, 6}, {0, 6, 12}, {1, 2, 9}, {0, 1}]:
        assert cycle_cover_min(forced) == cycle_cover_min_brute(forced), forced
    print("T1 g(U) (least cover of the 18-cycle containing U): DP agrees with brute force on 8 sets")
    stats = {}
    worst = 0
    count = 0
    def run(n, three, two, tag):
        nonlocal worst, count
        mu = min_unsat(n, three + two)
        used, edges = build_gadget(n, three, two)
        vc = exact_vc(n, used, edges)
        lo, hi = 9 * n + mu / 3.0, 9 * n + mu
        assert lo <= vc <= hi, (n, mu, vc, three, two)
        key = (tag, n, mu, vc - 9 * n)
        stats[key] = stats.get(key, 0) + 1
        count += 1
    # (a) copy-cycle formulas of 3-CNF on few variables (many unsatisfiable, minUnsat up to 3)
    #     no clause contains a variable with both signs, so that few formulas are satisfiable
    for m in (2, 3, 4, 5, 6):
        reps = {2: 100, 3: 150, 4: 150, 5: 80, 6: 25}[m]
        for _ in range(reps):
            nv = random.randint(1, 3)
            psi = []
            for _ in range(m):
                sg = [random.random() < 0.5 for _ in range(nv)]
                psi.append([(v, sg[v]) for v in (random.randrange(nv) for _ in range(3))])
            run(*copy_cycle_formula(psi), 'copy')
    # (b) planted: k disjoint copies of (Z or Z or Z) and (not Z or not Z or not Z)
    for k in (1, 2, 3):
        psi = []
        for j in range(k):
            psi += [[(j, True)] * 3, [(j, False)] * 3]
        run(*copy_cycle_formula(psi), 'planted')
    # (c) mixed formulas with arbitrary polarities in the 2-clauses (not from copy cycles)
    for n in (6, 9, 12, 15):
        for _ in range({6: 150, 9: 120, 12: 80, 15: 30}[n]):
            run(*random_mixed(n), 'mixed')
    print("T1 exact VC(G_phi) and exact minUnsat(phi) on %d instances; 9n + minUnsat/3 <= VC <= 9n + minUnsat holds in all" % count)
    agg = {}
    for (tag, n, mu, d), c in stats.items():
        agg[(tag, mu, d)] = agg.get((tag, mu, d), 0) + c
    print("   (family, minUnsat, VC - 9n): count")
    for key in sorted(agg):
        print("    ", key, agg[key])
    print("   VC = 9n + minUnsat in every instance:", all(mu == d for (_, mu, d) in agg))
    print("   instances with minUnsat >= 2:", sum(c for (tag, mu, d), c in agg.items() if mu >= 2),
          " largest n:", max(n for (_, n, _, _) in stats), " (%.0f s)" % (time.time() - t0))

# ----------------------------------------------------------------------------------------------------------
# T2
# ----------------------------------------------------------------------------------------------------------

def all_subspaces(n):
    """all subspaces of F_2^n as sorted tuples of a reduced echelon basis (ints)."""
    seen = set()
    def canon(vecs):
        basis = []
        for v in vecs:
            for b in basis:
                v = min(v, v ^ b)
            if v:
                basis.append(v)
                basis.sort(reverse=True)
        # fully reduce
        out = []
        for i, b in enumerate(basis):
            for c in basis[i + 1:]:
                b = min(b, b ^ c)
            out.append(b)
        # reduce upward as well
        changed = True
        while changed:
            changed = False
            for i in range(len(out)):
                for j in range(len(out)):
                    if i != j:
                        hb = out[j].bit_length() - 1
                        if out[i] >> hb & 1:
                            out[i] ^= out[j]; changed = True
        return tuple(sorted(out, reverse=True))
    frontier = [()]
    seen.add(())
    while frontier:
        nxt = []
        for B in frontier:
            span = {0}
            for b in B:
                span |= {s ^ b for s in span}
            for v in range(1, 1 << n):
                if v in span: continue
                C = canon(list(B) + [v])
                if C not in seen:
                    seen.add(C); nxt.append(C)
        frontier = nxt
    return sorted(seen, key=lambda B: (len(B), B))

def vanishing_masks(basis, dims):
    """dims = (n_1, ..., n_d): the legs.  A vector of F_2^(sum n_i) is an int, leg i in its own bit field.
    The form f_T(w) = T(w_1, ..., w_d).  f_T restricted to span(basis), as a POLYNOMIAL in the coordinates
    s_1..s_k of the basis, has for each multiset of d basis indices the coefficient
        sum over the distinct orderings (i_1..i_d) of the multiset of T(b_{i_1} leg 1, ..., b_{i_d} leg d).
    Returns the list of masks m (over the entries of T) such that f_T|W = 0 iff parity(T & m) = 0 for all m."""
    d = len(dims)
    offs = [sum(dims[:i]) for i in range(d)]
    comp = [[(b >> offs[i]) & ((1 << dims[i]) - 1) for i in range(d)] for b in basis]
    k = len(basis)
    masks = {}
    # entry index of T: mixed radix over the legs
    def entry_mask(vs):
        # the set of entries (j_1..j_d) with bit j_i set in vs[i]
        idxs = [0]
        mult = 1
        for i in range(d):
            bits = [j for j in range(dims[i]) if vs[i] >> j & 1]
            idxs = [x + mult * j for x in idxs for j in bits]
            mult *= dims[i]
        m = 0
        for x in idxs: m ^= 1 << x
        return m
    for tup in itertools.product(range(k), repeat=d):
        key = tuple(sorted(tup))
        vs = [comp[tup[i]][i] for i in range(d)]
        if all(vs):
            masks[key] = masks.get(key, 0) ^ entry_mask(vs)
    return [m for m in masks.values() if m]

def graded_limit(basis, dims, order):
    """the limit of (t^{a_1}, ..., t^{a_d}) W for t -> 0, with weights increasing along 'order' (a tuple of
    legs): leg order[0] receives the projection of W, leg order[1] the projection of W cap {leg order[0] = 0},
    and so on.  Returns the list of spans (sets of ints) A_i, by leg."""
    d = len(dims)
    offs = [sum(dims[:i]) for i in range(d)]
    span = {0}
    for b in basis:
        span |= {s ^ b for s in span}
    parts = [None] * d
    cur = span
    for leg in order:
        fm = ((1 << dims[leg]) - 1) << offs[leg]
        parts[leg] = {(w & fm) >> offs[leg] for w in cur}
        cur = {w for w in cur if not w & fm}
    return parts

def vanishes_on_product(T, parts, dims):
    d = len(dims)
    def val(vs):
        idxs = [0]; mult = 1
        for i in range(d):
            bits = [j for j in range(dims[i]) if vs[i] >> j & 1]
            idxs = [x + mult * j for x in idxs for j in bits]
            mult *= dims[i]
        r = 0
        for x in idxs: r ^= T >> x & 1
        return r
    for vs in itertools.product(*parts):
        if all(vs) and val(vs):
            return False
    return True

def dim_of(S):
    return len(S).bit_length() - 1

def par(x):
    return bin(x).count('1') & 1

def t2():
    t0 = time.time()
    dims = (2, 2, 2)
    subs = all_subspaces(6)
    assert len(subs) == 2825
    info = [(B, vanishing_masks(B, dims)) for B in subs]
    orders = list(itertools.permutations(range(3)))
    lims = [[graded_limit(B, dims, o) for o in orders] for B in subs]
    for L in lims:
        for parts in L:
            pass
    small = all_subspaces(2)       # 5 subspaces of F_2^2
    small_span = []
    for B in small:
        s = {0}
        for b in B: s |= {x ^ b for x in s}
        small_span.append(s)
    pairs = 0
    str_eq_sr = True
    hist = {}
    for T in range(256):
        strength = None
        for idx, (B, masks) in enumerate(info):
            if all(not par(T & m) for m in masks):
                pairs += 1
                codim = 6 - len(B)
                if strength is None or codim < strength: strength = codim
                for parts in lims[idx]:
                    assert sum(dim_of(p) for p in parts) == len(B)
                    assert vanishes_on_product(T, parts, dims), (T, B)
        sr = min(6 - dim_of(a) - dim_of(b) - dim_of(c)
                 for a in small_span for b in small_span for c in small_span
                 if vanishes_on_product(T, [a, b, c], dims))
        if sr != strength: str_eq_sr = False
        hist[(strength, sr)] = hist.get((strength, sr), 0) + 1
    print("T2 2x2x2 over F_2, exhaustive: %d pairs (T, W) with f_T|W = 0 as a polynomial (256 tensors, 2825 subspaces);" % pairs)
    print("   T vanishes on the graded limit A x B x C for all 6 orderings of the weights, dim A + dim B + dim C = dim W: True")
    print("   (strength, slice rank) histogram:", sorted(hist.items()), " str_F2 = sr_F2 for all 256:", str_eq_sr)
    # control: a false 'limit', the product of the three projections of W (not the graded limit), must fail somewhere.
    bad = 0
    for T in range(1, 256):
        for idx, (B, masks) in enumerate(info):
            if len(B) in (3, 4) and all(not par(T & m) for m in masks):
                span = {0}
                for b in B: span |= {s ^ b for s in span}
                proj = [{(w >> (2 * i)) & 3 for w in span} for i in range(3)]
                if not vanishes_on_product(T, proj, dims): bad += 1
    print("   control: the product of the three projections of W (instead of the graded limit) is NOT always a zero set: fails in %d pairs" % bad)
    # random planted pairs for larger formats
    for dims, trials, wd in (((3, 3, 3), 400, (5, 6, 7)), ((2, 2, 2, 2), 400, (4, 5, 6))):
        n = sum(dims); ne = 1
        for x in dims: ne *= x
        d = len(dims)
        done = 0; nonzero = 0
        ords = list(itertools.permutations(range(d)))
        for _ in range(trials):
            k = random.choice(wd)
            B = []
            span = {0}
            while len(B) < k:
                v = random.randrange(1, 1 << n)
                if v not in span:
                    B.append(v); span |= {s ^ v for s in span}
            masks = vanishing_masks(B, dims)
            # nullspace of the masks: random T with parity(T & m) = 0 for all m
            rows = []
            for m in masks:
                for r in rows: m = min(m, m ^ r)
                if m: rows.append(m)
            # solve by Gaussian elimination: free entries random
            rows.sort(reverse=True)
            T = random.randrange(1 << ne)
            # make rows reduced
            for i in range(len(rows)):
                for j in range(len(rows)):
                    if i != j and rows[j] >> (rows[i].bit_length() - 1) & 1:
                        rows[j] ^= rows[i]
            for r in rows:
                if par(T & r): T ^= 1 << (r.bit_length() - 1)
            assert all(not par(T & m) for m in masks)
            if T: nonzero += 1
            for o in random.sample(ords, 3):
                parts = graded_limit(B, dims, o)
                assert sum(dim_of(p) for p in parts) == k
                assert vanishes_on_product(T, parts, dims), (dims, B, T, o)
            done += 1
        print("   format %s: %d random pairs (W, f) with f|W = 0 (%d with f != 0), 3 random weight orderings each: f vanishes on the graded limit: True" % ('x'.join(map(str, dims)), done, nonzero))
    print("   (%.0f s)" % (time.time() - t0))

# ----------------------------------------------------------------------------------------------------------
# T3
# ----------------------------------------------------------------------------------------------------------

def t3():
    t0 = time.time()
    q = 3
    # tensor entry (i, j, k) -> bit i + 3 j + 9 k
    unit = sum(1 << (i + 3 * i + 9 * i) for i in range(q))
    reps = {}            # tensor -> list of (leg, vector)
    for leg in range(3):
        for u in range(1, 8):
            for M in range(1, 512):
                t = 0
                for a in range(3):
                    if not u >> a & 1: continue
                    for b in range(3):
                        for c in range(3):
                            if M >> (b + 3 * c) & 1:
                                idx = [None] * 3
                                idx[leg] = a
                                o = [l for l in range(3) if l != leg]
                                idx[o[0]] = b; idx[o[1]] = c
                                t |= 1 << (idx[0] + 3 * idx[1] + 9 * idx[2])
                reps.setdefault(t, []).append((leg, u))
    terms = sorted(reps)
    print("T3 slice-rank-one tensors in F_2^3 x F_2^3 x F_2^3: %d (with %d (leg, vector) representations)" % (len(terms), sum(len(v) for v in reps.values())))
    def ok(assign):
        by = [[], [], []]
        for (leg, u) in assign: by[leg].append(u)
        J = []
        for leg in range(3):
            vs = by[leg]
            span = {0}
            for v in vs:
                if v in span: return False        # dependent
                span |= {s ^ v for s in span}
            supp = 0
            for v in vs: supp |= v
            if bin(supp).count('1') != len(vs): return False     # span is not a coordinate subspace
            J.append(supp)
        return J[0] | J[1] | J[2] == 7 and J[0] & J[1] == 0 and J[0] & J[2] == 0 and J[1] & J[2] == 0
    decs = 0; assigns = 0; bad = 0
    profile = {}
    for i, a in enumerate(terms):
        r1 = unit ^ a
        for j in range(i, len(terms)):
            b = terms[j]
            c = r1 ^ b
            if c < b or c not in reps: continue
            if c == 0: continue
            decs += 1
            for A in itertools.product(reps[a], reps[b], reps[c]):
                assigns += 1
                key = tuple(sorted(sum(1 for (l, _) in A if l == leg) for leg in range(3)))
                profile[key] = profile.get(key, 0) + 1
                if not ok(A): bad += 1
    print("   unordered decompositions of <3> into three slice-rank-one terms over F_2: %d; leg assignments: %d; violating the fullness statement: %d" % (decs, assigns, bad))
    print("   leg profiles (sorted |I_1|, |I_2|, |I_3|): count ", sorted(profile.items()))
    # control: the test must be able to fail: <2> + (rank one with a non-coordinate vector) written with 3 terms
    ctrl = [(0, 0b011), (0, 0b101), (0, 0b110)]
    print("   control (three leg-1 vectors e0+e1, e0+e2, e1+e2, dependent over F_2): accepted:", ok(ctrl), " (%.0f s)" % (time.time() - t0))

if __name__ == '__main__':
    which = sys.argv[1:] or ['1', '2', '3']
    if '1' in which: t1()
    if '2' in which: t2()
    if '3' in which: t3()
