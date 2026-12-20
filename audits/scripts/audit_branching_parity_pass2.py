#!/usr/bin/env python3
"""Second AI audit, pass 2 (run 309) of proofs/BRANCHING_HF_CLAUDE.md and proofs/PARITY_BOUND_CLAUDE.md.
Builder written from the text of Appendix A of papers/subrank_complexity.tex (not from the pass 1 script).
Standard library only.  Modes: build | pq | hyp
"""
import sys, random, itertools
from fractions import Fraction

def build(phi):
    """phi: list of clauses, each a 3-tuple of nonzero ints (multiset clauses allowed).
    Returns cells (list of 3-tuples of value ids), names, labels (value -> linear form dict), info."""
    occ = {}                                   # variable -> list of (clause index, literal slot, sign)
    for ci, cl in enumerate(phi):
        for i, l in enumerate(cl):
            occ.setdefault(abs(l), []).append((ci, i, l > 0))
    names, adj_edges = [], []                  # edges: (u, v, colour or None, kind)
    vid = {}
    def V(n):
        if n not in vid: vid[n] = len(names); names.append(n)
        return vid[n]
    cyc_edge = {}                              # (x, i) -> edge index of e_i = v_i v_{i+1}
    edges = []                                 # [u, v, colour]
    att = {}                                   # (x, pos) -> (clause, slot)
    for x, L in occ.items():
        n = 4 * len(L)
        for i in range(n): V(('v', x, i))
        for i in range(n):
            cyc_edge[(x, i)] = len(edges); edges.append([V(('v', x, i)), V(('v', x, (i + 1) % n)), None])
        for j, (ci, slot, pos) in enumerate(L):
            p = 4 * j + 1 if pos else 4 * j
            att[(x, p)] = (ci, slot)
    clause_edge = {}
    for ci, cl in enumerate(phi):
        V(('c', ci))
    for (x, p), (ci, slot) in att.items():
        clause_edge[(ci, slot)] = len(edges); edges.append([V(('c', ci)), V(('v', x, p)), slot + 1])
    # Lemma A1, literally: at an attachment with prescribed colour r the two cycle edges get the two other
    # colours; segments between consecutive attachments are coloured as in the proof.
    for x, L in occ.items():
        n = 4 * len(L)
        ps = sorted(p for (y, p) in att if y == x)
        for p in ps:
            r = att[(x, p)][1] + 1
            a, b = [c for c in (1, 2, 3) if c != r]
            edges[cyc_edge[(x, (p - 1) % n)]][2] = a
            edges[cyc_edge[(x, p)]][2] = b
        for k, p in enumerate(ps):
            q = ps[(k + 1) % len(ps)]
            d = (q - p) % n or n               # number of edges of the segment e_p .. e_{q-1}
            assert d >= 3
            seg = [cyc_edge[(x, (p + s) % n)] for s in range(d)]
            a, b = edges[seg[0]][2], edges[seg[-1]][2]
            if d == 3:
                edges[seg[1]][2] = [c for c in (1, 2, 3) if c not in (a, b)][0]
            else:
                for s in range(1, d - 2):
                    edges[seg[s]][2] = [c for c in (1, 2, 3) if c != edges[seg[s - 1]][2]][0]
                edges[seg[d - 2]][2] = [c for c in (1, 2, 3) if c not in (edges[seg[d - 3]][2], b)][0]
    N = len(names)
    inc = [[] for _ in range(N)]
    for ei, (u, v, c) in enumerate(edges):
        assert c in (1, 2, 3)
        inc[u].append(ei); inc[v].append(ei)
    cells = []
    nval = len(edges)
    priv = {}
    for v in range(N):
        cols = [edges[e][2] for e in inc[v]]
        assert len(set(cols)) == len(cols), 'colouring not proper at %r' % (names[v],)
        cell = []
        for f in (1, 2, 3):
            es = [e for e in inc[v] if edges[e][2] == f]
            if es: cell.append((f, 'e', es[0]))
            else: cell.append((f, 'p', v)); priv[v] = f
        cells.append(tuple(cell))
    # colour constraint at attachments
    for (x, p), (ci, slot) in att.items():
        v = vid[('v', x, p)]
        assert sorted(edges[e][2] for e in inc[v]) == [1, 2, 3]
    # Lemma A2 labels as exact linear forms in the free cycle-edge variables
    form = {}
    dep = {}
    for ci, cl in enumerate(phi):
        gh = []
        for slot in range(3):
            e = clause_edge[(ci, slot)]; a = edges[e][1]
            x, p = names[a][1], names[a][2]; n = 4 * len(occ[x])
            gh.append((cyc_edge[(x, (p - 1) % n)], cyc_edge[(x, p)]))
        six = [e for pr in gh for e in pr]
        assert len(set(six)) == 6
        dep[six[0]] = six[1:]
    alldep = set(dep); allrhs = [e for r in dep.values() for e in r]
    assert len(set(allrhs)) == len(allrhs) and not (set(allrhs) & alldep)   # dependent edges well defined
    def X(e):
        if e in dep: return {f: -1 for f in dep[e]}
        return {e: 1}
    def add(*fs):
        out = {}
        for s, f in fs:
            for k, c in f.items():
                out[k] = out.get(k, 0) + s * c
        return {k: c for k, c in out.items() if c}
    lab = {}
    for ei, (u, v, c) in enumerate(edges):
        if names[u][0] == 'c':
            a = v; x, p = names[a][1], names[a][2]; n = 4 * len(occ[x])
            lab[(c, 'e', ei)] = add((-1, X(cyc_edge[(x, (p - 1) % n)])), (-1, X(cyc_edge[(x, p)])))
        else:
            lab[(c, 'e', ei)] = X(ei)
    for v, f in priv.items():
        g, h = inc[v]
        lab[(f, 'p', v)] = add((-1, X(g)), (-1, X(h)))
    return cells, names, lab, dict(occ=occ, vid=vid, att=att)

def check_support(cells, lab):
    # degree two, linear, exact tightness (zero sums, labels pairwise distinct as forms in each coordinate)
    cnt = {}
    for c in cells:
        for v in c: cnt[v] = cnt.get(v, 0) + 1
    assert max(cnt.values()) <= 2
    for a, b in itertools.combinations(cells, 2):
        assert sum(1 for f in range(3) if a[f] == b[f]) <= 1
    for c in cells:
        tot = {}
        for v in c:
            for k, co in lab[v].items(): tot[k] = tot.get(k, 0) + co
        assert not any(tot.values()), 'cell sum not zero'
    shapes = {}
    for f in (1, 2, 3):
        vals = [v for v in lab if v[0] == f]
        forms = [tuple(sorted(lab[v].items())) for v in vals]
        assert len(set(forms)) == len(forms), 'two equal labels in coordinate %d' % f
    allforms = [tuple(sorted(l.items())) for l in lab.values()]
    assert len(set(allforms)) == len(allforms)
    for l in lab.values():
        key = (sum(1 for c in l.values() if c > 0), sum(1 for c in l.values() if c < 0))
        assert all(abs(c) == 1 for c in l.values())
        shapes[key] = shapes.get(key, 0) + 1
    return shapes

def box_cells(cells, S):
    used = [set(cells[s][f] for s in S) for f in range(3)]
    return [i for i, c in enumerate(cells) if all(c[f] in used[f] for f in range(3))]

def is_matching(cells, S):
    return all(len(set(cells[s][f] for s in S)) == len(S) for f in range(3))

def is_induced(cells, S):
    return is_matching(cells, S) and len(box_cells(cells, S)) == len(S)

def count_transversals(cells, S):
    """number of sets R of |S| cells of the box of S, pairwise distinct in every coordinate."""
    B = box_cells(cells, S); q = len(S)
    first = sorted(set(cells[s][0] for s in S))
    by = {a: [b for b in B if cells[b][0] == a] for a in first}
    def rec(i, u2, u3):
        if i == q: return 1
        return sum(rec(i + 1, u2 | {cells[b][1]}, u3 | {cells[b][2]}) for b in by[first[i]]
                   if cells[b][1] not in u2 and cells[b][2] not in u3)
    return rec(0, frozenset(), frozenset()), len(B)

def graph(cells):
    n = len(cells); adj = [set() for _ in range(n)]
    for i, j in itertools.combinations(range(n), 2):
        if any(cells[i][f] == cells[j][f] for f in range(3)): adj[i].add(j); adj[j].add(i)
    return adj

def max_sets(cells, want_induced):
    """all maximum matchings (independent sets of the cell graph), or the maximum induced matching size."""
    adj = graph(cells); n = len(cells); best = [0, []]
    order = sorted(range(n), key=lambda v: -len(adj[v]))
    def rec(k, S, banned):
        rest = [v for v in order[k:] if v not in banned]
        if len(S) + len(rest) < best[0] or (want_induced and len(S) + len(rest) <= best[0]): return
        if not rest:
            if want_induced:
                if is_induced(cells, S) and len(S) > best[0]: best[0] = len(S); best[1] = [list(S)]
            elif len(S) > best[0]: best[0] = len(S); best[1] = [list(S)]
            elif len(S) == best[0]: best[1].append(list(S))
            return
        v = rest[0]; kk = order.index(v) + 1
        rec(kk, S + [v], banned | adj[v])
        rec(kk, S, banned | {v})
    if want_induced:
        # induced matchings are not hereditary under the "maximal independent" pruning: enumerate all independent
        # sets by decreasing size instead
        for size in range(n, 0, -1):
            found = [None]
            def rs(k, S, banned):
                if found[0] is not None: return
                if len(S) == size:
                    if is_induced(cells, S): found[0] = list(S)
                    return
                rest = [v for v in range(k, n) if v not in banned]
                if len(S) + len(rest) < size: return
                for v in rest:
                    rs(v + 1, S + [v], banned | adj[v])
                    if found[0] is not None: return
            rs(0, [], frozenset())
            if found[0] is not None: return size, found[0]
        return 0, []
    rec(0, [], frozenset())
    return best[0], best[1]

def tval(phi):
    return 2 * sum(len(cl) for cl in phi)

def sat(phi):
    vs = sorted({abs(l) for cl in phi for l in cl})
    return any(all(any((l > 0) == a[vs.index(abs(l))] for l in cl) for cl in phi)
               for a in itertools.product((False, True), repeat=len(vs)))

def restrict(phi, x, b):
    out = []
    for cl in phi:
        if any(abs(l) == x and (l > 0) == b for l in cl): continue
        rest = [l for l in cl if abs(l) != x]
        if not rest: return None
        out.append(tuple(rest + [rest[0]] * (3 - len(rest))))
    return out

def mode_build(seed, N):
    rng = random.Random(seed); stats = {}; shapes_all = set()
    hand = [[(1, 1, 1)], [(1, 2, 2)], [(1, 1, 1), (-1, -1, -1)], [(1, 1, -1)], [(1, -1, 2), (2, 2, -1)],
            [(1, 2, 3), (-1, -2, -3)]]
    for it in range(N + len(hand)):
        if it < len(hand): phi = hand[it]
        else:
            nv = rng.randint(1, 3)
            phi = [tuple(rng.choice((-1, 1)) * rng.randint(1, nv) for _ in range(3)) for _ in range(rng.randint(1, 3))]
        cells, names, lab, info = build(phi)
        shapes_all |= set(check_support(cells, lab))
        assert len(cells) == 4 * 3 * len(phi) + len(phi)
        nu, S = max_sets(cells, True)
        t = tval(phi); s = sat(phi)
        assert nu <= t and (nu == t) == s
        key = ('sat' if s else 'unsat', nu - t); stats[key] = stats.get(key, 0) + 1
    print('build: %d multiset formulas (Appendix A builder, Lemma A1 colouring as written):' % (N + len(hand)))
    print('  all linear, degree two, exact tightness (zero sums, labels pairwise distinct as linear forms)')
    print('  label shapes (positive terms, negative terms) seen:', sorted(shapes_all))
    print('  (satisfiable?, nu_ind - t) ->', sorted(stats.items()))

def even_class(names):
    return [i for i, n in enumerate(names) if n[0] == 'v' and n[2] % 2 == 0]

def mode_pq():
    for phi in ([(1, 1, 1)], [(1, 2, 2)], [(1, 1, 1), (-1, -1, -1)]):
        cells, names, lab, info = build(phi); check_support(cells, lab)
        t = tval(phi); nu, _ = max_sets(cells, True)
        m, Ms = max_sets(cells, False)
        E = even_class(names)
        tr, nb = count_transversals(cells, E)
        print('phi =', phi, ': cells', len(cells), 't', t, 'nu_ind', nu, 'nu(supp)', m, '; number of maximum matchings', len(Ms))
        print('   even class: size', len(E), 'box cells', nb, 'transversals', tr)
        hist = {}
        for S in Ms:
            tr, nb = count_transversals(cells, S)
            hist[(nb, tr)] = hist.get((nb, tr), 0) + 1
        print('   maximum matchings: (box cells, transversals) -> count', sorted(hist.items()))
        odd = any(k[1] % 2 for k in hist)
        print('   => pq = nu(supp) = %d = t + %d' % (m, m - t) if odd else '   => no odd box among maximum matchings')

def witness(phi, x, flips):
    """S: on C_x a two-faced set (odd class on [1, flips-3], even class after, one extra cell), even or odd
    classes elsewhere, chosen by brute force over the other cycles; returns the best induced matching found."""
    cells, names, lab, info = build(phi); check_support(cells, lab)
    vid = info['vid']; occ = info['occ']
    n = 4 * len(occ[x])
    best = None
    others = [y for y in occ if y != x]
    cx_opts = []
    for a in range(0, n):
        for b in range(a + 1, n):
            # runs of length 2 at (a, a+1) and (b, b+1); alternate elsewhere
            if (b - a) % 2 == 0: continue
            pos = []; p = (a + 2) % n
            while p != (b + 1) % n: pos.append(p); p = (p + 2) % n
            p = (b + 2) % n
            while p != (a + 1) % n: pos.append(p); p = (p + 2) % n
            if len(set(pos)) == n // 2 - 1: cx_opts.append(pos)
    for pos in cx_opts:
        for par in itertools.product((0, 1), repeat=len(others)):
            S = [vid[('v', x, p)] for p in pos]
            for y, e in zip(others, par):
                S += [vid[('v', y, p)] for p in range(e, 4 * len(occ[y]), 2)]
            if is_induced(cells, S):
                return cells, S, pos
    return cells, None, None

def mode_hyp():
    conf = [(1, 1, 1), (-1, -1, -1)]
    cells, names, lab, info = build(conf)
    nu_conf, _ = max_sets(cells, True)
    print('conflict gadget: cells', len(cells), 't', tval(conf), 'nu_ind', nu_conf, '(exact search)')
    two = [(1, 1, 1), (-1, -1, -1), (2, 2, 2), (-2, -2, -2)]
    c2, n2, l2, _ = build(two); check_support(c2, l2)
    comp = [[i for i, nm in enumerate(n2) if (nm[0] == 'v' and nm[1] == y) or (nm[0] == 'c' and nm[1] // 2 == y - 1)] for y in (1, 2)]
    assert not (set(v for i in comp[0] for v in c2[i]) & set(v for i in comp[1] for v in c2[i]))
    print('T_conf (+) T_conf: cells', len(c2), 't', tval(two), '; the two parts share no value, so nu_ind =', 2 * nu_conf)
    # (B): phi without unit clause on x
    X, Y, Z, U, W = 1, 2, 3, 4, 5
    phiB = [(-X, Y, Y), (-X, -Y, -Y), (-X, Z, Z), (-X, -Z, -Z), (X, U, U), (X, -U, -U), (X, W, W), (X, -W, -W)]
    phiU = [(-X, Y, Y), (-X, -Y, -Y), (-X, Z, Z), (-X, -Z, -Z), (X, X, X)]
    for tag, phi in (('B', phiB), ('U', phiU)):
        assert not sat(phi)
        t = tval(phi)
        cells, S, pos = witness(phi, X, None)
        assert S is not None and is_induced(cells, S) and len(S) == t - 1
        print('(%s) phi = %s' % (tag, phi))
        print('   unsatisfiable; cells', len(cells), 't', t, '; induced matching of size t - 1 =', len(S),
              'verified from the definition; positions on C_x:', sorted(pos))
        rhs = []
        for b in ((True, False) if tag == 'B' else (True,)):
            r = restrict(phi, X, b)
            assert r is not None and not sat(r)
            vs = sorted({abs(l) for cl in r for l in cl})
            # r is a disjoint union of conflict gadgets on its variables
            assert sorted(r) == sorted([(v, v, v) for v in vs] + [(-v, -v, -v) for v in vs])
            nu_r = nu_conf * len(vs)
            print('   phi|x=%d = %s : t = %d, nu_ind = %d' % (b, r, tval(r), nu_r))
            rhs.append(nu_r + t - tval(r))
        print('   right-hand side of (%s) with nu_ind in place of Q: %d  <  %d <= nu_ind(phi) <= Q(T_phi)' % (tag, max(rhs), len(S)))
        assert max(rhs) < len(S)

if __name__ == '__main__':
    m = sys.argv[1]
    if m == 'build': mode_build(int(sys.argv[2]) if len(sys.argv) > 2 else 309, int(sys.argv[3]) if len(sys.argv) > 3 else 60)
    elif m == 'pq': mode_pq()
    elif m == 'hyp': mode_hyp()
