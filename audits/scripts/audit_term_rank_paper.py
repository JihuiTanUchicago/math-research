#!/usr/bin/env python3
"""Audit run 40: checks for papers/term_rank_char2.tex that go beyond proofs/TERM_RANK_F2_CLAUDE.md.
Standard library only.  Modes:
  cb      Lemma 2.1 (Cauchy-Binet for Det) for even d over F_3, F_5 (d = 2, 4), char 2 (d = 3, 4, 5 over F_2),
          and failure control for d = 3 over F_3; signed Det, rectangular T, arbitrary q x n_f matrices.
  expand  expansion of Det along the last index of the first factor (downward closure of hq), F_3 and F_5, d = 3, 4.
  sharp   Proposition 4.1: E_d intersecting for odd d; f_+^d + f_-^d = 2 E_d over F_3, F_5, F_7 (d = 3, 5, 7).
  limit   Proposition 7.1 on random 3-CNF (own builder of a support with the stated properties): the box of S has
          exactly one transversal; and the 26-cell example: t = 12, induced matching number 11.
"""
import sys, itertools, random

def perms(q):
    out = []
    for p in itertools.permutations(range(q)):
        s = 1
        for i in range(q):
            for j in range(i + 1, q):
                if p[i] > p[j]: s = -s
        out.append((p, s))
    return out

def Det(S, q, d, p):
    """S: dict cell -> value mod p, cubical q^d; signed first hyperdeterminant."""
    P = perms(q); tot = 0
    for combo in itertools.product(P, repeat=d - 1):
        sg = 1
        for (_, s) in combo: sg *= s
        v = sg
        for i in range(q):
            v = v * S.get((i,) + tuple(c[0][i] for c in combo), 0) % p
            if v == 0: break
        tot = (tot + v) % p
    return tot

def det(M, p):
    q = len(M); tot = 0
    for (pm, s) in perms(q):
        v = s
        for i in range(q): v = v * M[i][pm[i]] % p
        tot += v
    return tot % p

def act(T, fmt, As, q, p):
    d = len(fmt); S = {}
    for out in itertools.product(range(q), repeat=d):
        v = 0
        for c, t in T.items():
            w = t
            for f in range(d):
                w = w * As[f][out[f]][c[f]] % p
                if w == 0: break
            v += w
        if v % p: S[out] = v % p
    return S

def mode_cb():
    rng = random.Random(40)
    for (p, d, q, n, num, expect_ok) in [(3, 2, 2, 3, 200, True), (3, 4, 2, 3, 150, True), (5, 4, 2, 3, 150, True),
                                         (5, 2, 3, 4, 100, True), (2, 3, 2, 3, 200, True), (2, 5, 2, 3, 40, True),
                                         (2, 3, 3, 4, 60, True), (3, 3, 2, 3, 200, False), (5, 3, 2, 3, 200, False)]:
        bad = 0
        for _ in range(num):
            fmt = tuple(rng.choice([n, n - 1 if n - 1 >= q else n, n]) for _ in range(d))
            T = {c: rng.randrange(1, p) for c in itertools.product(*[range(m) for m in fmt]) if rng.random() < 0.6}
            As = [[[rng.randrange(p) for _ in range(fmt[f])] for _ in range(q)] for f in range(d)]
            lhs = Det(act(T, fmt, As, q, p), q, d, p)
            rhs = 0
            for Js in itertools.product(*[list(itertools.combinations(range(m), q)) for m in fmt]):
                co = 1
                for f in range(d):
                    co = co * det([[As[f][i][j] for j in Js[f]] for i in range(q)], p) % p
                    if co == 0: break
                if co == 0: continue
                sub = {}
                for idx in itertools.product(range(q), repeat=d):
                    c = tuple(Js[f][idx[f]] for f in range(d))
                    if c in T: sub[idx] = T[c]
                rhs = (rhs + co * Det(sub, q, d, p)) % p
            if lhs != rhs: bad += 1
        print('cb F%d d = %d q = %d n <= %d instances %d mismatches %d (%s)' %
              (p, d, q, n, num, bad, 'identity expected' if expect_ok else 'control, mismatches expected'))
        assert (bad == 0) == expect_ok

def mode_expand():
    rng = random.Random(41)
    for (p, d, q) in [(3, 3, 3), (5, 3, 3), (3, 4, 3), (5, 4, 2), (2, 3, 3)]:
        bad = 0
        for _ in range(100):
            S = {c: rng.randrange(p) for c in itertools.product(range(q), repeat=d)}
            tot = 0
            for js in itertools.product(range(q), repeat=d - 1):
                sg = 1
                for j in js: sg *= (-1) ** (q - 1 + j)
                minor = {}
                for c in itertools.product(range(q), repeat=d):
                    if c[0] == q - 1 or any(c[k + 1] == js[k] for k in range(d - 1)): continue
                    nc = (c[0],) + tuple(c[k + 1] - (c[k + 1] > js[k]) for k in range(d - 1))
                    minor[nc] = S[c]
                tot += sg * S[(q - 1,) + js] * Det(minor, q - 1, d, p)
            if tot % p != Det(S, q, d, p): bad += 1
        print('expand F%d d = %d q = %d instances 100 mismatches %d' % (p, d, q, bad)); assert bad == 0

def mode_sharp():
    for d in (3, 5, 7):
        ev = [x for x in itertools.product((0, 1), repeat=d) if sum(x) % 2 == 0]
        assert all(any(a == b for a, b in zip(x, y)) for x in ev for y in ev)
        for p in (3, 5, 7):
            for x in itertools.product((0, 1), repeat=d):
                val = (1 + (-1) ** sum(x)) % p        # coefficient of e_x in f_+^d + f_-^d
                assert val == (2 if sum(x) % 2 == 0 else 0)
        print('sharp d = %d: supp E_d intersecting (%d cells); f_+^d + f_-^d = 2 E_d' % (d, len(ev)))
    # even d: complementary even words exist
    assert sum((1, 1, 0, 0)) % 2 == 0 and sum((0, 0, 1, 1)) % 2 == 0
    # Q(E_3) over F_2 is 1: by Theorem 6.2 (audited in run 39, mode cube of audit_term_rank.py)

def build(phi, rng):
    """phi: list of clauses, each a list of 3 literals (var, sign).  Returns (cells, S, clause cells, t).
    Cells are triples of values; a value is (coordinate, name).  Cycle of variable x: 4 k_x cells, consecutive cells share
    one value; coordinates of the cycle edges are chosen so that the attachment of each occurrence has its free
    coordinate equal to the position of the literal in its clause (always possible: see colouring below)."""
    occ = {}
    for ci, cl in enumerate(phi):
        for pos, (x, sgn) in enumerate(cl): occ.setdefault(x, []).append((ci, pos, sgn))
    cells = {}; S = []; fresh = itertools.count()
    for x, lst in occ.items():
        L = 4 * len(lst)
        need = {}
        for j, (ci, pos, sgn) in enumerate(lst): need[4 * j + (0 if sgn else 1)] = (pos, ci)
        # edge i joins cells i and i+1 (mod L); cell i has edges i-1 and i; free coordinate = the third one.
        col = None
        for last in (0, 1, 2):          # colour of edge L-1, fixed first; memoised search (no exponential backtracking)
            dead = set()
            def search(i, prev, acc):
                if i == L - 1:
                    ok = last != prev and not (i in need and need[i][0] in (prev, last))
                    return acc + [last] if ok else None
                if (i, prev) in dead: return None
                order = [0, 1, 2]; rng.shuffle(order)
                for c in order:
                    if c == prev: continue
                    if i in need and need[i][0] in (prev, c): continue
                    r = search(i + 1, c, acc + [c])
                    if r: return r
                dead.add((i, prev)); return None
            col = search(0, last, [])
            if col: break
        assert col is not None
        for i in range(L):
            v = [None, None, None]
            e0, e1 = (i - 1) % L, i
            v[col[e0]] = ('e', x, e0); v[col[e1]] = ('e', x, e1)
            free = 3 - col[e0] - col[e1]
            if i in need: assert free == need[i][0]; v[free] = ('a', need[i][1], need[i][0])
            else: v[free] = ('p', next(fresh))
            cells[('cyc', x, i)] = tuple(v)
            if i % 2 == 0: S.append(('cyc', x, i))
    cl = []
    for ci in range(len(phi)):
        cells[('cl', ci)] = tuple(('a', ci, f) for f in range(3)); cl.append(('cl', ci))
    return cells, S, cl, sum(2 * len(l) for l in occ.values())

def transversals(cells, names, box, limit=3):
    """count sets of len(box[0]) cells among names, inside the box, pairwise distinct in every coordinate, covering it"""
    inb = [n for n in names if all(cells[n][f] in box[f] for f in range(3))]
    first = sorted(box[0], key=repr); cnt = 0
    by0 = {}
    for n in inb: by0.setdefault(cells[n][0], []).append(n)
    def rec(k, used1, used2):
        nonlocal cnt
        if cnt >= limit: return
        if k == len(first): cnt += 1; return
        for n in by0.get(first[k], []):
            c = cells[n]
            if c[1] in used1 or c[2] in used2: continue
            rec(k + 1, used1 | {c[1]}, used2 | {c[2]})
    rec(0, frozenset(), frozenset())
    return cnt, len(inb)

def max_induced_matching(cells):
    names = list(cells); n = len(names)
    best = 0
    def induced(sel):
        box = [set(cells[m][f] for m in sel) for f in range(3)]
        if any(len(b) < len(sel) for b in box): return False
        return sum(1 for m in names if all(cells[m][f] in box[f] for f in range(3))) == len(sel)
    # induced matchings are hereditary: depth-first search with pruning
    def rec(i, sel):
        nonlocal best
        if len(sel) + (n - i) <= best: return
        if i == n:
            best = max(best, len(sel)); return
        if induced(sel + [names[i]]): rec(i + 1, sel + [names[i]])
        rec(i + 1, sel)
    rec(0, [])
    return best

def mode_limit():
    rng = random.Random(42); tested = 0; with_clause_in_box = 0
    for _ in range(300):
        nv = rng.randrange(1, 5); nc = rng.randrange(1, 6)
        phi = [[(rng.randrange(nv), rng.random() < 0.7) for _ in range(3)] for _ in range(nc)]
        cells, S, cl, t = build(phi, rng)
        assert len(S) == t
        # every value in at most two cells
        cnt = {}
        for c in cells.values():
            for f in range(3): cnt[(f, c[f])] = cnt.get((f, c[f]), 0) + 1
        assert max(cnt.values()) <= 2
        box = [set(cells[m][f] for m in S) for f in range(3)]
        assert all(len(b) == t for b in box)
        k, inbox = transversals(cells, list(cells), box)
        assert k == 1, (phi, k)
        tested += 1; with_clause_in_box += (inbox > t)
    print('limit: %d random formulas, box of S has exactly one transversal in all; %d of them have a clause cell in the box'
          % (tested, with_clause_in_box))
    phi = [[(0, True)] * 3, [(0, False)] * 3]
    cells, S, cl, t = build(phi, rng)
    print('limit: example (x|x|x)&(~x|~x|~x): cells %d, t = %d, induced matching number %d'
          % (len(cells), t, max_induced_matching(cells)))

if __name__ == '__main__':
    {'cb': mode_cb, 'expand': mode_expand, 'sharp': mode_sharp, 'limit': mode_limit}[sys.argv[1]]()
