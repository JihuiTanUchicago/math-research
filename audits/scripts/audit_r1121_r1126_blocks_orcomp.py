#!/usr/bin/env python3
"""Auditor tests (run 62) for proofs/CLIQUE_NEGATION_LIMITED_CLAUDE.md Sections 6 to 11.
Standard library only.  Modes:
  lemD    function-level first-NOT dichotomy on small block hosts (+ negative control violating (T)/(K))
  circ    circuit-level run of the Lemma D0 / Lemma G procedure on explicit circuits with NOT gates
  famE    Lemma E random deletion: direct check of (L), (T), bound on N
  claimK  deterministic claim inside Lemma E': no type-1(a0), no type-2(j)  =>  (K) for k >= j + C(j,2) a0
  arith   the numerical inequalities used in Lemmas E, E' and the corollaries
"""
import sys, random, itertools, math
from itertools import combinations

def clique_k(edges, k, verts):
    es = set(edges)
    for S in combinations(verts, k):
        if all((a, b) in es for a, b in combinations(S, 2)):
            return True
    return False

# ---------------------------------------------------------------- lemD
def random_monotone(nbits, rng):
    """random monotone function on nbits bits as a list of 0/1 of length 2^nbits (up-closure of random points)"""
    gens = [rng.randrange(1, 1 << nbits) for _ in range(rng.randint(1, 4))]
    return [1 if any((x & g) == g for g in gens) else 0 for x in range(1 << nbits)]

def lemD(blocks, F1, F2, k, trials, seed):
    rng = random.Random(seed)
    verts = sorted(set(v for Q in blocks for v in Q))
    edges = sorted(set(e for Q in blocks for e in combinations(sorted(Q), 2)))
    E1 = [e for e in edges if any(set(e) <= set(blocks[i]) for i in F1)]
    E2 = [e for e in edges if any(set(e) <= set(blocks[i]) for i in F2)]
    assert set(E1).isdisjoint(E2) and len(E1) + len(E2) == len(edges)
    idx = {e: i for i, e in enumerate(edges)}
    n = len(edges)
    m1 = sum(1 << idx[e] for e in E1); m2 = sum(1 << idx[e] for e in E2)
    val = [1 if clique_k([edges[i] for i in range(n) if x >> i & 1], k, verts) else 0 for x in range(1 << n)]
    a = b = fail = 0
    for _ in range(trials):
        B = random_monotone(n, rng)
        # C_0 agrees with CLIQUE where B = 1, C_1 where B = 0, arbitrary elsewhere
        C0 = [val[x] if B[x] else rng.randint(0, 1) for x in range(1 << n)]
        C1 = [val[x] if not B[x] else rng.randint(0, 1) for x in range(1 << n)]
        hs = [x for x in range(1 << n) if x & ~m1 == 0 and not val[x] and B[x]]
        if hs:
            a += 1
            h = rng.choice(hs)
            y = m2
            while True:   # all subsets y of E2
                if C0[h | y] != val[y]: fail += 1; break
                if y == 0: break
                y = (y - 1) & m2
        else:
            b += 1
            x = m1
            while True:
                if (C1[x] | B[x]) != val[x]: fail += 1; break
                if x == 0: break
                x = (x - 1) & m1
    return a, b, fail

# ---------------------------------------------------------------- circ
class Circ:
    """gates: ('in', var) | ('c', bit) | ('and', i, j) | ('or', i, j) | ('not', i); output = last gate"""
    def __init__(self, n): self.n = n; self.g = [('in', v) for v in range(n)]; self.out = None
    def add(self, *t): self.g.append(t); return len(self.g) - 1
    def tables(self, fixed):
        """truth tables (python ints over 2^n rows); fixed: dict var -> bit (rows with other values are simply unused)"""
        n = self.n; full = (1 << (1 << n)) - 1; tabs = []
        for t in self.g:
            if t[0] == 'in':
                v = t[1]
                if v in fixed: tabs.append(full if fixed[v] else 0)
                else:
                    blk = ((1 << (1 << v)) - 1) << (1 << v); per = 1 << (v + 1); x = 0
                    for s in range(0, 1 << n, per): x |= blk << s
                    tabs.append(x)
            elif t[0] == 'c': tabs.append(full if t[1] else 0)
            elif t[0] == 'and': tabs.append(tabs[t[1]] & tabs[t[2]])
            elif t[0] == 'or': tabs.append(tabs[t[1]] | tabs[t[2]])
            else: tabs.append(full & ~tabs[t[1]])
        return tabs
    def size(self): return sum(1 for t in self.g if t[0] in ('and', 'or', 'not'))
    def nots(self): return [i for i, t in enumerate(self.g) if t[0] == 'not']

def build(N, r, gname, rng, T):
    """a circuit with exactly T NOT gates computing OR_N o g; NOT gates are introduced by function-preserving rewrites"""
    C = Circ(N * r)
    def g(c, vs):
        if gname == 'and': 
            w = vs[0]
            for v in vs[1:]: w = c.add('and', w, v)
            return w
        if gname == 'maj3':
            a, b, d = vs
            return c.add('or', c.add('or', c.add('and', a, b), c.add('and', a, d)), c.add('and', b, d))
        if gname == 'thr2of4':
            ws = [c.add('and', x, y) for x, y in combinations(vs, 2)]; w = ws[0]
            for v in ws[1:]: w = c.add('or', w, v)
            return w
    def mux(c, u, w):       # u = (u and w) or (u and not w): one NOT gate
        return c.add('or', c.add('and', u, w), c.add('and', u, c.add('not', w)))
    wires = []; budget = T
    for i in range(N):
        w = g(C, list(range(i * r, (i + 1) * r)))
        if budget and rng.random() < 0.5:
            w = mux(C, w, rng.randrange(len(C.g))); budget -= 1
        wires.append(w)
    out = wires[0]
    for w in wires[1:]:
        out = C.add('or', out, w)
        if budget and rng.random() < 0.6:
            kind = rng.random()
            if kind < 0.5 or budget < 2:
                out = mux(C, out, rng.randrange(len(C.g))); budget -= 1
            else:               # double negation: the second NOT reads a non-monotone wire
                out = C.add('not', C.add('not', out)); budget -= 2
    while budget:               # spend what is left
        if budget >= 2 and rng.random() < 0.5: out = C.add('not', C.add('not', out)); budget -= 2
        else: out = mux(C, out, rng.randrange(len(C.g))); budget -= 1
    C.out = out
    return C

def gval(gname, bits):
    s = sum(bits)
    return {'and': s == len(bits), 'maj3': s >= 2, 'thr2of4': s >= 2}[gname]

def run_circ(N, r, gname, T, steps, seed):
    """steps <= floor(log2 N) applications of the step of Lemma D0 to the first NOT gates (Lemma G when steps < T)"""
    rng = random.Random(seed); C = build(N, r, gname, rng, T); n = N * r
    assert len(C.nots()) == T
    size0 = C.size(); fixed = {}; live = list(range(N)); rows = range(1 << n)
    def fval(x, copies): return any(gval(gname, [x >> (c * r + t) & 1 for t in range(r)]) for c in copies)
    def consistent(x): return all((x >> v & 1) == b for v, b in fixed.items())
    # the start circuit computes f
    tab = C.tables({})[C.out]
    assert all((tab >> x & 1) == fval(x, live) for x in rows)
    cases = ''
    for _ in range(steps):
        ns = C.nots()
        if not ns: break
        i0 = ns[0]; bw = C.g[i0][1]; tabs = C.tables(fixed); B = tabs[bw]
        # monotone in the free variables?
        half = len(live) // 2; F1, F2 = live[:half], live[half:]
        v1 = [c * r + t for c in F1 for t in range(r)]; v2 = [c * r + t for c in F2 for t in range(r)]
        base = sum(b << v for v, b in fixed.items())
        hs = []
        for bits in itertools.product((0, 1), repeat=len(v1)):
            x = base | sum(b << v for b, v in zip(bits, v1))
            if not fval(x, F1) and (B >> x & 1): hs.append(bits)
        if hs:
            cases += 'A'; h = rng.choice(hs)
            for b, v in zip(h, v1): fixed[v] = b
            C.g[i0] = ('c', 0); live = F2
        else:
            cases += 'B'
            for v in v2: fixed[v] = 0
            C.g[i0] = ('c', 1); C.out = C.add('or', C.out, bw); live = F1
        tab = C.tables(fixed)[C.out]
        for x in rows:
            if consistent(x): assert (tab >> x & 1) == fval(x, live), ('step fails', cases)
    assert len(C.nots()) == T - len(cases)
    assert C.size() - (T - len(C.nots())) <= size0 + len(cases)   # constants replace NOT gates; one OR per case B
    assert C.size() <= size0 + cases.count('B')
    assert len(live) >= N >> steps and len(live) >= 1
    return cases

# ---------------------------------------------------------------- famE
def famE(m, R, seed):
    rng = random.Random(seed); N0 = int(m ** 1.5 / (2 * R ** 3))
    blocks = [frozenset(rng.sample(range(m), R)) for _ in range(N0)]
    alive = [True] * N0; pairblk = {}
    for i, Q in enumerate(blocks):                      # (L): delete the later block of each violating pair
        ok = True
        for e in combinations(sorted(Q), 2):
            if e in pairblk: ok = False; break
        if ok:
            for e in combinations(sorted(Q), 2): pairblk[e] = i
        else: alive[i] = False
    nL = sum(alive)
    # (T): triangles with three distinct blocks; delete one block of each
    changed = True
    while changed:
        changed = False
        adj = {}
        for e, i in pairblk.items():
            if alive[i]:
                adj.setdefault(e[0], {})[e[1]] = i; adj.setdefault(e[1], {})[e[0]] = i
        for u in adj:
            for v, i in adj[u].items():
                if v < u or not alive[i]: continue
                for w, j in adj[v].items():
                    if w <= v or not alive[j] or not alive[i]: continue
                    l = adj[u].get(w)
                    if l is not None and alive[l] and len({i, j, l}) == 3:
                        alive[l] = False; changed = True
    fam = [blocks[i] for i in range(N0) if alive[i]]
    # direct verification of (L) and (T)
    for A, Bq in combinations(fam, 2): assert len(A & Bq) <= 1
    eb = {}
    for i, Q in enumerate(fam):
        for e in combinations(sorted(Q), 2): eb[e] = i
    adj = {}
    for (u, v) in eb: adj.setdefault(u, set()).add(v); adj.setdefault(v, set()).add(u)
    tri = 0
    for (u, v), i in eb.items():
        for w in adj[u] & adj[v]:
            if w > v:
                tri += 1
                assert eb[(u, w)] == i and eb[(v, w)] == i
    return N0, nL, len(fam), m ** 1.5 / (4 * R ** 3), tri

# ---------------------------------------------------------------- claimK
def claimK(m, R, N0, seed):
    rng = random.Random(seed); fam = []; used = set()
    for _ in range(N0):
        Q = tuple(sorted(rng.sample(range(m), R))); es = set(combinations(Q, 2))
        if es & used: continue
        used |= es; fam.append(frozenset(Q))
    eb = {}
    for i, Q in enumerate(fam):
        for e in combinations(sorted(Q), 2): eb[e] = i
    adj = {v: set() for v in range(m)}
    for (u, v) in eb: adj[u].add(v); adj[v].add(u)
    # A = max over blocks Q, v outside Q of |N(v) n Q|  (type-1(a0) exists iff a0 <= A)
    A = max((len(adj[v] & Q) for Q in fam for v in range(m) if v not in Q), default=0)
    # all maximal cliques (Bron-Kerbosch), kmax = largest clique not inside a block, J = largest 'rainbow' clique
    best = [0, 0]
    def inside_block(S): 
        S = sorted(S)
        return len(S) < 2 or (len(S) >= 2 and all(eb[(a, b)] == eb[(S[0], S[1])] for a, b in combinations(S, 2)))
    def rainbow_max(S):
        S = sorted(S); bestr = 0
        def ext(cur, cand, usedb):
            nonlocal bestr
            bestr = max(bestr, len(cur))
            for t, x in enumerate(cand):
                bs = [eb[tuple(sorted((x, y)))] for y in cur]
                if len(set(bs)) == len(bs) and not (set(bs) & usedb):
                    ext(cur + [x], cand[t + 1:], usedb | set(bs))
        ext([], S, set()); return bestr
    def bk(Rs, P, X):
        if not P and not X:
            if not inside_block(Rs): best[0] = max(best[0], len(Rs))
            best[1] = max(best[1], rainbow_max(Rs)); return
        for v in list(P):
            bk(Rs | {v}, P & adj[v], X & adj[v]); P = P - {v}; X = X | {v}
    bk(set(), set(range(m)), set())
    kmax, J = best
    a0, j = A + 1, J + 1          # smallest parameters with no configuration of type 1, type 2
    bound = j + (j * (j - 1) // 2) * a0
    sharper = j + (j * (j - 1) // 2) * (a0 - 2)   # what the greedy actually needs to fail: k > (j-1) + C(j-1,2)(a0-2)
    return len(fam), A, J, kmax, bound, (j - 1) + ((j - 1) * (j - 2) // 2) * max(a0 - 3, 0) + 1

# ---------------------------------------------------------------- arith
def arith():
    out = []
    for m, R in [(64, 2), (144, 3), (10 ** 4, 5), (10 ** 6, 40), (10 ** 9, 500)]:
        if m < 16 * R * R: continue
        x = m ** 1.5 / (2 * R ** 3); N0 = math.floor(x)
        pL = (R * (R - 1) / 2) ** 2 / (m * (m - 1) / 2); pT = m ** 3 * (R / m) ** 6
        bad = N0 * (N0 - 1) / 2 * pL + N0 ** 3 * pT          # unordered pairs, ordered triples (over-count)
        out.append(('E', m, R, N0, round(bad / N0, 4), N0 - bad >= x / 2))
    for lg in [64, 256, 1024, 4096, 2 ** 14, 2 ** 16]:           # lg = log2 m ; Lemma E' / R257 parameters
        k = lg ** 3
        # smallest R with k <= (R/log2 R)^(2/3)/4
        lo = 4.0; hi = 2.0 ** 200
        while hi / lo > 1.0000001:
            mid = math.sqrt(lo * hi)
            if (mid / math.log2(mid)) ** (2 / 3) / 4 >= k: hi = mid
            else: lo = mid
        Rr = hi; a0 = math.ceil(4 * lg / math.log2(Rr)); j = math.ceil(2 * lg / math.log2(Rr)) + 1
        jmax = j
        while (jmax + 1) + (jmax + 1) * jmax // 2 * a0 <= k: jmax += 1
        okE = j + j * (j - 1) // 2 * a0 <= k
        loss = 4 * math.log2(Rr) + 3            # log2 n - floor(log2 N) <= 4 log2 R + 3 - 1 (+ floor)
        out.append(("E'", 'log2 m', lg, 'log2 R', round(math.log2(Rr), 2), 'a0', a0, 'j needed', j, 'j max', jmax, 'ok', okE,
                    'NOT-gate loss / log2 log2 m', round(loss / math.log2(lg), 2)))
    return out

if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'lemD':
        print('two blocks sharing a point, k=3   ', lemD([(0, 1, 2), (2, 3, 4)], [0], [1], 3, 400, 1))
        print('three blocks, (T) holds, k=3       ', lemD([(0, 1, 2), (2, 3, 4), (4, 5, 6)], [0, 2], [1], 3, 60, 2))
        print('K4 blocks sharing a point, k=3     ', lemD([(0, 1, 2, 3), (3, 4, 5, 6)], [0], [1], 3, 6, 3))
        print('NEGATIVE CONTROL triangle of blocks', lemD([(0, 1, 2), (2, 3, 4), (4, 5, 0)], [0], [1, 2], 3, 60, 4))
    elif mode == 'circ':
        tot = {}
        for (N, r, gname, T, steps) in [(4, 2, 'and', 2, 2), (4, 3, 'maj3', 2, 2), (2, 4, 'thr2of4', 1, 1), (3, 3, 'maj3', 1, 1),
                                        (4, 2, 'and', 4, 2), (4, 3, 'maj3', 5, 2), (2, 3, 'maj3', 3, 1), (8, 1, 'and', 3, 3)]:
            cs = {}
            for seed in range(150):
                c = run_circ(N, r, gname, T, steps, seed); cs[c] = cs.get(c, 0) + 1
            print((N, r, gname, 'NOT gates', T, 'steps', steps), sorted(cs.items()))
    elif mode == 'famE':
        for m, R in [(400, 3), (1024, 4), (2500, 4), (3600, 5)]:
            print((m, R), 'N0, after (L), after (T), bound m^1.5/(4R^3), triangles (all inside one block): ', famE(m, R, 7))
    elif mode == 'claimK':
        viol = 0; rows = []
        for (m, R, N0) in [(13, 3, 60), (15, 3, 80), (16, 4, 60), (21, 5, 60), (25, 5, 80), (20, 3, 120)]:
            for seed in range(8):
                N, A, J, kmax, bound, sharp = claimK(m, R, N0, seed)
                if kmax >= bound: viol += 1
                rows.append((m, R, N, 'A', A, 'J', J, 'kmax', kmax, 'bound', bound))
        for rr in rows[::8]: print(rr)
        print('families', len(rows), 'violations of kmax < j + C(j,2) a0:', viol)
    elif mode == 'arith':
        for o in arith(): print(o)
