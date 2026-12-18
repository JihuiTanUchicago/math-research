#!/usr/bin/env python3
"""Audit pass 1 of proofs/HARDNESS_MAGNIFICATION_STREAMING_ROABP_MANUSCRIPT_IMPLEMENTATION_CHATGPT.md
(round 62).  Python 3 standard library only.

Independent implementation over F_2, written from the text of Lemmas 1 to 3 and Theorems 4, 5
(not a port of the JavaScript appendix: restrictions are absorbed to the right, products are
absorbed into the first layer of the right factor, linear algebra is a separate class).

T1  Lemma 1 (identity test, independent orders) against brute force, with planted identities
    f(order pi) + f(order sigma, Nisan form) + g + g' = 0 and a control.
T2  Lemma 2 (truncated rank and skeleton) against brute-force flattening ranks.
T3  Lemma 3, combinatorial part: halving search with backtracking finds a path of good cuts
    iff some permutation has all prefix ranks <= w (all permutations enumerated), on and off promise;
    number of rank tests against the bound of the proof.
T4  The 8-variable example of Section 7: all 256 cut ranks, minimal width, the forced cut.
T5  Whole pipeline (Theorem 5) on hidden-order instances; the example with the forced cut.
T6  Off promise: the pipeline either fails or returns an exact evaluator.
"""
import itertools, random, sys

def par(x): return bin(x).count("1") & 1
def rowmul(x, M):
    y = 0; i = 0
    while x:
        if x & 1: y ^= M[i]
        x >>= 1; i += 1
    return y

class LB:
    """incremental basis; combination masks refer to the members in order of insertion"""
    def __init__(s): s.red = []; s.n = 0
    def reduce(s, v):
        c = 0
        for r, cm, pb in s.red:
            if (v >> pb) & 1: v ^= r; c ^= cm
        return v, c
    def add(s, v):
        v, c = s.reduce(v)
        if v:
            s.red.append((v, c ^ (1 << s.n), v.bit_length() - 1)); s.n += 1
            return True, s.n - 1
        return False, c
    def solve(s, v):
        v, c = s.reduce(v)
        if v: raise ValueError("not in span")
        return c

# program: (o, u, m, v, w); m[i] = (M0, M1), each a list of exactly w rows
def mk(o, u, m, v, w): return (tuple(o), u, [tuple(list(M) + [0] * (w - len(M)) for M in L) for L in m], v, w)
def const(b): return mk((), 1, [], b, 1)
def ev(p, x):
    o, a, m, v, w = p
    for i, j in enumerate(o): a = rowmul(a, m[i][(x >> j) & 1])
    return par(a & v)
def val(P, x):
    z = 0
    for p in P: z ^= ev(p, x)
    return z
def matmul(A, B): return [rowmul(r, B) for r in A]
def restrict(p, S, x):
    """fix the variables of the mask S to the bits of x; fixed layers are absorbed to the right"""
    o, u, m, v, w = p
    no, nm, pend = [], [], None
    for i, j in enumerate(o):
        if (S >> j) & 1:
            M = m[i][(x >> j) & 1]
            pend = M if pend is None else matmul(pend, M)
        else:
            L = m[i] if pend is None else (matmul(pend, m[i][0]), matmul(pend, m[i][1]))
            no.append(j); nm.append(L); pend = None
    if pend is not None:
        if nm: # trailing fixed layers: absorb to the left into the last kept layer
            nm[-1] = (matmul(nm[-1][0], pend), matmul(nm[-1][1], pend))
        else: u = rowmul(u, pend)
    return mk(no, u, nm, v, w)
def prod(p, q):
    if not p[0]:
        return q if ev(p, 0) else mk(q[0], 0, q[2], q[3], q[4])
    if not q[0]:
        return p if ev(q, 0) else mk(p[0], 0, p[2], p[3], p[4])
    w = max(p[4], q[4])
    first = tuple([rowmul(q[1], M) if (p[3] >> i) & 1 else 0 for i in range(w)] for M in q[2][0])
    # the boundary state of p is carried unchanged; q's first layer reads it through v_p u_q^T
    return mk(p[0] + q[0], p[1], list(p[2]) + [first] + list(q[2][1:]), q[3], w)
def dsum(P):
    if len(P) == 1: return P[0]
    o = P[0][0]; off = 0; u = v = 0; m = [([], []) for _ in o]
    for p in P:
        assert p[0] == o
        u |= p[1] << off; v |= p[3] << off
        for i in range(len(o)):
            for b in (0, 1): m[i][b].extend(r << off for r in p[2][i][b])
        off += p[4]
    return (o, u, [tuple(L) for L in m], v, off)

CNT = {"pit": 0, "rank": 0, "maxprog": 0, "maxwidth": 0}
def single_zero(p):
    R = [p[1]]
    for L in p[2]:
        B = LB(); N = []
        for r in R:
            for M in L:
                y = rowmul(r, M)
                if B.add(y)[0]: N.append(y)
        R = N
    return all(par(r & p[3]) == 0 for r in R)
def pit(P, literal=False):
    """Lemma 1.  literal=True: no grouping by order, no removal of zero summands."""
    CNT["pit"] += 1
    if not literal:
        g = {}
        for p in P: g.setdefault(p[0], []).append(p)
        P = [dsum(v) for v in g.values()]
        P = [p for p in P if not single_zero(p)]
    if not P: return True
    CNT["maxprog"] = max(CNT["maxprog"], len(P)); CNT["maxwidth"] = max(CNT["maxwidth"], max(p[4] for p in P))
    if len(P) == 1: return single_zero(P[0])
    A, B = P[0], P[1:]
    o, u, m, v, w = A
    def check(S, x, deps):
        asg = [x] + deps
        return pit([dsum([restrict(p, S, a) for a in asg]) for p in B], literal)
    R, X, S = [], [], 0
    if u: R, X = [u], [0]
    elif not check(0, 0, []): return False
    for i, j in enumerate(o):
        S |= 1 << j
        lb = LB(); NR = []; NX = []; todo = []
        for r, x in zip(R, X):
            for b in (0, 1):
                y = rowmul(r, m[i][b]); xx = x | (b << j)
                new, c = lb.add(y)
                if new: NR.append(y); NX.append(xx)
                else: todo.append((xx, c))
        for xx, c in todo:
            if not check(S, xx, [NX[l] for l in range(len(NX)) if (c >> l) & 1]): return False
        R, X = NR, NX
    return all(par(r & v) == val(B, x) for r, x in zip(R, X))

def mask(vs):
    s = 0
    for j in vs: s |= 1 << j
    return s
def witness(P, vars):
    if pit(P): return None
    x = 0
    for j in vars:
        Z = [restrict(p, 1 << j, 0) for p in P]
        if pit(Z): x |= 1 << j; P = [restrict(p, 1 << j, 1 << j) for p in P]
        else: P = Z
    return x
def skeleton(P, vars, S, w):
    """Lemma 2: min(rank, w+1); for rank <= w also pivots a, b, factors L, R and the inverse minor"""
    CNT["rank"] += 1
    sm = mask(S); bm = mask(vars) & ~sm
    a, b = [], []
    while True:
        r = len(a)
        lb = LB()
        for x in a: lb.add(sum(val(P, x | y) << k for k, y in enumerate(b)))
        inv = [lb.solve(1 << j) for j in range(r)]       # inv[j] = row j of the inverse minor
        L = [[restrict(p, bm, y) for p in P] for y in b]
        R = [[restrict(p, sm, x) for p in P] for x in a]
        E = list(P)
        for j in range(r):
            for i in range(r):
                if (inv[j] >> i) & 1: E += [prod(p, q) for p in L[j] for q in R[i]]
        x = witness(E, vars)
        if x is None: return dict(r=r, a=a, b=b, L=L, R=R, inv=inv)
        if r == w: return dict(r=w + 1)
        a.append(x & sm); b.append(x & bm)
def halving(good, U, R, counter):
    """Lemma 3 search; good(frozenset) -> bool; returns an order of R after the prefix set U, or None"""
    if len(R) <= 1: return list(R)
    for H in itertools.combinations(R, len(R) // 2):
        counter[0] += 1
        if not good(U | set(H)): continue
        l = halving(good, U, list(H), counter)
        if l is None: continue
        r = halving(good, U | set(H), [x for x in R if x not in H], counter)
        if r is not None: return l + r
    return None
def rebuild(P, vars, w):
    if pit(P):
        z = const(0)
        for j in vars: z = prod(z, mk((j,), 1, [([1], [1])], 1, 1))
        return z
    o = halving(lambda C: skeleton(P, vars, sorted(C), w)["r"] <= w, frozenset(), list(vars), [0])
    if o is None: raise ValueError("no width-w order")
    prev = skeleton(P, vars, [], w); m = []
    for i, j in enumerate(o):
        cur = skeleton(P, vars, o[:i + 1], w)
        lb = LB()
        for x in cur["a"]: lb.add(sum(val(P, x | y) << k for k, y in enumerate(cur["b"])))
        m.append(tuple([lb.solve(sum(val(P, x | y | (bb << j)) << k for k, y in enumerate(cur["b"]))) for x in prev["a"]]
                       for bb in (0, 1)))
        prev = cur
    v = sum(val(P, x) << k for k, x in enumerate(prev["a"]))
    return mk(o, 1, m, v, w)
def compress(P, vars, w, forced=None):
    if pit(P): return []
    if len(vars) <= 1: return [rebuild(P, vars, w)]
    K = None
    for H in ([forced] if forced else itertools.combinations(vars, len(vars) // 2)):
        K = skeleton(P, vars, list(H), w)
        if K["r"] <= w: S = list(H); break
        K = None
    if K is None: raise ValueError("no balanced cut")
    B = [j for j in vars if j not in S]
    L = [rebuild(p, S, w) for p in K["L"]]; R = [rebuild(p, B, w) for p in K["R"]]
    return [prod(L[j], R[i]) for j in range(K["r"]) for i in range(K["r"]) if (K["inv"][j] >> i) & 1]
def stream(bits, n, w):
    """variable 0 is the most significant address bit; the stream is consumed once"""
    stack = {}; cnt = 0; worst = 0
    for b in bits:
        P = [const(1)] if b else []; k = 0
        while k in stack:
            left = stack.pop(k); j = n - k - 1
            sel = lambda c: mk((j,), 1, [([0 if c else 1], [1 if c else 0])], 1, 1)
            Q = [prod(sel(0), p) for p in left] + [prod(sel(1), p) for p in P]
            worst = max(worst, len(Q))
            P = compress(Q, list(range(j, n)), w); k += 1
            assert len(P) <= w * w and all(p[4] <= w for p in P), "cap"
        stack[k] = P; cnt += 1
    assert cnt == 1 << n and list(stack) == [n]
    return stack[n], worst
def addr(i, n): return sum(((i >> (n - 1 - j)) & 1) << j for j in range(n))
def table(P, n): return [val(P, addr(i, n)) for i in range(1 << n)]

# ---- brute force on functions given as dict x -> bit
def brank(f, vars, S):
    B = [j for j in vars if j not in S]
    def asg(i, V): return sum(((i >> k) & 1) << j for k, j in enumerate(V))
    lb = LB(); r = 0
    for i in range(1 << len(S)):
        row = sum(f(asg(i, S) | asg(k, B)) << k for k in range(1 << len(B)))
        r += lb.add(row)[0]
    return r
def nisan(f, order):
    """minimal program of f in the given order, built from residual functions (any width)"""
    n = len(order); X = [0]; m = []
    def resid(x, i):
        rest = order[i:]
        return sum(f(x | sum(((t >> k) & 1) << j for k, j in enumerate(rest))) << t for t in range(1 << len(rest)))
    if resid(0, 0) == 0: X = []
    for i, j in enumerate(order):
        lb = LB(); NX = []; rows = ([], [])
        for x in X:
            for b in (0, 1):
                new, c = lb.add(resid(x | (b << j), i + 1))
                if new: NX.append(x | (b << j)); c = 1 << c
                rows[b].append(c)
        m.append(rows); X = NX
    w = max([1] + [len(M) for L in m for M in L] + [max([r.bit_length() for M in L for r in M] + [0]) for L in m])
    v = sum(f(x) << k for k, x in enumerate(X))
    return mk(order, 1 if resid(0, 0) else 0, m, v, w)
def rand_prog(rng, n, w, weighted):
    o = list(range(n)); rng.shuffle(o)
    m = [tuple([rng.randrange(1 << w) if weighted else 1 << rng.randrange(w) for _ in range(w)] for b in (0, 1)) for _ in o]
    return mk(o, rng.randrange(1, 1 << w) if weighted else 1, m, rng.randrange(1, 1 << w), w)

def main():
    rng = random.Random(62)
    # T1
    n = 5; agree = nz = planted = ctl = lit = 0
    for t in range(120):
        P = [rand_prog(rng, n, 2, True) for _ in range(3)]
        truth = all(val(P, x) == 0 for x in range(1 << n)); nz += not truth
        assert pit(P) == truth; agree += 1
        if t < 25: assert pit(P, literal=True) == truth; lit += 1
    for t in range(60):
        f, g = rand_prog(rng, n, 2, True), rand_prog(rng, n, 3, True)
        o1 = list(range(n)); rng.shuffle(o1); o2 = list(range(n)); rng.shuffle(o2)
        f2 = nisan(lambda x: ev(f, x), o1); g2 = nisan(lambda x: ev(g, x), o2)
        assert all(ev(f, x) == ev(f2, x) and ev(g, x) == ev(g2, x) for x in range(1 << n))
        P = [f, g, f2, g2]; rng.shuffle(P)
        assert pit(P); planted += 1
        if t < 12: assert pit(P, literal=True); lit += 1
        # control: one more nonzero summand of width 1 (a monomial indicator)
        c = mk(list(range(n)), 1, [([0], [1])] * n, 1, 1)
        assert not pit(P + [c]); ctl += 1
        if t < 12: assert not pit(P + [c], literal=True); lit += 1
    print("T1 Lemma 1: %d random sums of 3 programs agree with brute force (%d nonzero); %d planted identities"
          " with 4 programs in up to 4 orders accepted; %d controls rejected; literal recursion (no grouping) on %d of them"
          % (agree, nz, planted, ctl, lit))
    # T2
    tests = full = 0
    for t in range(40):
        P = [rand_prog(rng, n, 2, True) for _ in range(rng.choice((1, 2, 3)))]
        f = lambda x: val(P, x)
        for S in ([], [0], [1, 3], [0, 2, 4], [0, 1, 2, 3], [0, 1, 2, 3, 4], [2, 4], [1, 2, 3]):
            w = rng.choice((1, 2, 3, 4)); K = skeleton(P, list(range(n)), S, w); br = brank(f, list(range(n)), S)
            assert K["r"] == min(br, w + 1); tests += 1
            if K["r"] <= w:
                full += 1
                for x in range(1 << n):      # exact skeleton identity f = L P^-1 R
                    z = 0
                    for j in range(K["r"]):
                        for i in range(K["r"]):
                            if (K["inv"][j] >> i) & 1: z ^= val(K["L"][j], x) & val(K["R"][i], x)
                    assert z == f(x)
    print("T2 Lemma 2: %d truncated ranks agree with brute-force flattening ranks; skeleton identity exact on all"
          " points in the %d cases with rank <= w" % (tests, full))
    # T3
    stat = {}; worst = 0.0
    for k in (3, 4, 5, 6):
        vars = list(range(k)); yes = no = 0
        for t in range(60 if k < 6 else 25):
            kind = t % 3
            if kind == 0: tt = [rng.randrange(2) for _ in range(1 << k)]
            else:
                P = [rand_prog(rng, k, 2, True) for _ in range(kind)]; tt = [val(P, x) for x in range(1 << k)]
            f = lambda x: tt[x]
            for w in (1, 2, 3):
                cache = {}
                def good(C):
                    C = frozenset(C)
                    if C not in cache: cache[C] = brank(f, vars, sorted(C)) <= w
                    return cache[C]
                exists = any(all(good(p[:i]) for i in range(k + 1)) for p in itertools.permutations(vars))
                cnt = [0]; o = halving(good, frozenset(), vars, cnt)
                assert (o is not None) == exists
                if o is not None: assert all(good(o[:i]) for i in range(k + 1)); yes += 1
                else: no += 1
                # bound of the proof: product over depths of 2^(ceil(k/2^j)+1)
                bound = 1; d = k
                while d > 1: bound *= 2 ** (d + 1); d = (d + 1) // 2
                assert cnt[0] <= bound; worst = max(worst, cnt[0] / bound)
        stat[k] = (yes, no)
    print("T3 Lemma 3 search = existence of a width-w order over all permutations: (found, none) per k:", stat,
          "; rank tests / bound of the proof at most %.3f" % worst)
    # T4
    tr = [[[0,2],[0,2],[2,0]],[[0,1],[1,1],[2,0]],[[0,1],[2,0],[2,2]],[[1,1],[1,1],[0,2]],[[1,2],[2,0],[2,2]],
          [[1,0],[1,2],[0,1]],[[2,2],[1,1],[2,1]],[[0,1],[0,0],[0,2]]]
    ex = mk(list(range(8)), 1, [tuple([1 << r[b] for r in L] for b in (0, 1)) for L in tr], 1, 3)
    tt = [ev(ex, x) for x in range(256)]; f = lambda x: tt[x]; V = list(range(8))
    rk = {C: brank(f, V, [j for j in V if (C >> j) & 1]) for C in range(256)}
    def reach(w):
        ok = {0}
        for C in sorted(range(256), key=lambda c: bin(c).count("1")):
            if C in ok:
                for j in V:
                    D = C | (1 << j)
                    if D != C and rk[D] <= w: ok.add(D)
        return ok
    def coreach(w, ok):
        co = {255} if 255 in ok else set()
        for C in sorted(ok, key=lambda c: -bin(c).count("1")):
            if C in co:
                for j in V:
                    if (C >> j) & 1 and (C ^ (1 << j)) in ok: co.add(C ^ (1 << j))
        return co
    minw = min(w for w in range(1, 9) if 255 in reach(w))
    S = mask([3, 4, 5, 7]); ok = reach(3); onpath = coreach(3, ok)
    bal = [C for C in range(256) if bin(C).count("1") == 4]
    goodbal = [C for C in bal if rk[C] <= 3]
    print("T4 example: minimal width over all orders = %d; rank(S) = %d, predecessors %s; S reachable by good cuts: %s;"
          " good balanced cuts %d of 70, of which on some valid order %d"
          % (minw, rk[S], [rk[S ^ (1 << j)] for j in (3, 4, 5, 7)], S in ok, len(goodbal), len([C for C in goodbal if C in onpath])))
    assert minw == 3 and rk[S] == 3 and all(rk[S ^ (1 << j)] == 4 for j in (3, 4, 5, 7)) and S not in ok
    assert all(skeleton([ex], V, [j for j in V if (C >> j) & 1], 3)["r"] == min(4, rk[C]) for C in bal)
    q = compress([ex], V, 3, forced=[3, 4, 5, 7])
    assert all(val(q, x) == tt[x] for x in range(256)) and len(q) <= 9 and all(p[4] <= 3 for p in q)
    print("   forced cut S: exact on 256 points, %d terms of width <= 3; all 70 balanced truncated ranks agree with brute force" % len(q))
    # T5
    rows = []; CNT["maxprog"] = 0
    for (n, w, cases, weighted) in [(3, 2, 10, False), (4, 2, 10, True), (5, 2, 6, True), (6, 2, 3, False), (4, 3, 6, True),
                                    (5, 3, 4, False), (6, 3, 2, True)]:
        mt = mq = 0; trivial = 0
        for c in range(cases):
            p = rand_prog(rng, n, w, weighted); t = table([p], n); trivial += (sum(t) in (0, 1 << n))
            q, worst_in = stream(iter(t), n, w)
            assert table(q, n) == t
            mt = max(mt, len(q)); mq = max(mq, worst_in)
        rows.append((n, w, cases, weighted, mt, mq, trivial, CNT["maxprog"])); CNT["maxprog"] = 0
    print("T5 Theorem 5, hidden random orders, exact on every point: (n, w, cases, weighted, max output terms,"
          " max terms entering a merge, constant functions, max number of distinct orders in one identity test)")
    for r in rows: print("   ", r)
    for k in CNT: CNT[k] = 0
    z, worst_in = stream(iter(table([ex], 8)), 8, 3)
    assert table(z, 8) == table([ex], 8)
    print("   example through the stream: exact on 256 points, %d output terms, max %d terms entering a merge (cap 18);"
          " identity tests %d, rank computations %d, at most %d distinct-order programs of width <= %d in one identity test"
          % (len(z), worst_in, CNT["pit"], CNT["rank"], CNT["maxprog"], CNT["maxwidth"]))
    # T6
    res = {"fail": 0, "exact_on_promise": 0, "exact_off_promise": 0}
    n = 4; V = list(range(n))
    for t in range(60):
        tt = [rng.randrange(2) for _ in range(1 << n)]; lex = [tt[addr(i, n)] for i in range(1 << n)]
        f = lambda x: tt[x]
        prom = any(all(brank(f, V, list(p[:i])) <= 2 for i in range(n + 1)) for p in itertools.permutations(V))
        try:
            q, _ = stream(iter(lex), n, 2)
        except (ValueError, AssertionError):
            assert not prom; res["fail"] += 1; continue
        assert all(val(q, x) == tt[x] for x in range(1 << n))
        res["exact_on_promise" if prom else "exact_off_promise"] += 1
    print("T6 random 4-variable functions, w = 2:", res, "(never a wrong evaluator)")
    # structured 6-variable functions L1(x0,x1,x2) R1(x3,x4,x5) + L2 R2: the cut 3|3 is good by construction
    res = {"fail": 0, "exact_on_promise": 0, "exact_off_promise": 0}
    n = 6; V = list(range(n)); shown = False
    for t in range(80):
        l = [[rng.randrange(2) for _ in range(8)] for _ in range(2)]; r = [[rng.randrange(2) for _ in range(8)] for _ in range(2)]
        if t % 2: r[1] = [r[1][y] & (y & 1) for y in range(8)]; r[0] = [r[0][y & 6] for y in range(8)]
        tt = [(l[0][x & 7] & r[0][x >> 3]) ^ (l[1][x & 7] & r[1][x >> 3]) for x in range(64)]
        lex = [tt[addr(i, n)] for i in range(64)]; f = lambda x: tt[x]
        rk = {C: brank(f, V, [j for j in V if (C >> j) & 1]) for C in range(64)}
        ok = {0}
        for C in sorted(range(64), key=lambda c: bin(c).count("1")):
            if C in ok: ok |= {C | (1 << j) for j in V if rk[C | (1 << j)] <= 2}
        prom = 63 in ok
        try:
            q, _ = stream(iter(lex), n, 2)
        except (ValueError, AssertionError):
            assert not prom; res["fail"] += 1; continue
        assert all(val(q, x) == tt[x] for x in range(64))
        res["exact_on_promise" if prom else "exact_off_promise"] += 1
        if not prom and not shown:
            shown = True; print("   first off-promise success: truth table (x0 least significant index bit)", "".join(map(str, tt)), "terms", len(q))
    print("T6b 6-variable functions with a good 3|3 cut, w = 2:", res, "(never a wrong evaluator)")
    print("ALL CHECKS PASSED")

if __name__ == "__main__":
    main()
