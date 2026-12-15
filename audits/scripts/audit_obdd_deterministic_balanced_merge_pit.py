#!/usr/bin/env python3
"""Audit run 257: the Boolean-grid whitebox identity test for a sum of c
ROABPs with different given orders (Lemma A of round 61,
proofs/HARDNESS_MAGNIFICATION_CORE_AUDIT_EXACT_BOOLEAN_SYNTHESIS_CHATGPT.md,
Section 2), which round 61 offers as a self-contained replacement of GKST
Theorem 3.2 inside round 53.  Implemented literally (dependency relations of
A along its own order, tested recursively on B with block direct sums) and
compared with brute force.  Standard library only.
It is NOT plugged into the merge pipeline: there the residual E_r has up to
c + r^2 c^2 summands (264 for w = 2) and the width grows as w -> w(w+1) at
every level of the recursion, far beyond any run."""
import itertools, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from audit_obdd_deterministic_balanced_merge_pass1 import Term, mmul, sum_ev, lemma_a, random_obdd, cut_rank

MAXW = [0]
def pad(t, V):
    miss = [v for v in V if v not in t.order]
    return Term(t.order + miss, t.layers + [([[1]], [[1]])] * len(miss), t.const)

def dsum(ts):
    """Block direct sum of programs with the same order and layer shapes."""
    ts = [t for t in ts if t.const]
    if not ts: return None
    k = len(ts[0].order)
    if k == 0:
        return Term([], [], sum(t.const for t in ts) & 1)
    layers = []
    for i in range(k):
        Ms = []
        for bit in (0, 1):
            blocks = [t.layers[i][bit] for t in ts]
            if k == 1:
                M = [[sum(b[0][0] for b in blocks) & 1]]
            elif i == 0:
                M = [sum((b[0] for b in blocks), [])]
            elif i == k - 1:
                M = [row for b in blocks for row in b]
            else:
                R = sum(len(b) for b in blocks); C = sum(len(b[0]) for b in blocks)
                M = [[0] * C for _ in range(R)]
                r0 = c0 = 0
                for b in blocks:
                    for a, row in enumerate(b):
                        for c, x in enumerate(row): M[r0 + a][c0 + c] = x
                    r0 += len(b); c0 += len(b[0])
            Ms.append(M)
        layers.append(tuple(Ms))
    return Term(ts[0].order, layers, 1)

def express(vec, basis):
    """Indices S with vec = sum_{i in S} basis[i] over F2, or None."""
    n = len(basis)
    for m in range(1 << n):
        acc = [0] * len(vec)
        for i in range(n):
            if m >> i & 1: acc = [x ^ y for x, y in zip(acc, basis[i])]
        if acc == vec: return [i for i in range(n) if m >> i & 1]
    return None

def pit(terms):
    """True iff the sum of the programs vanishes on the Boolean cube."""
    terms = [t for t in terms if t.const]
    if not terms: return True
    V = sorted(set(v for t in terms for v in t.order))
    terms = [pad(t, V) for t in terms]
    for t in terms: MAXW[0] = max(MAXW[0], t.width())
    if not V: return sum(t.const for t in terms) & 1 == 0
    A, B = terms[0], terms[1:]
    basis = [({}, [1])]
    rels = []
    for v, (M0, M1) in zip(A.order, A.layers):
        nb = []
        for p, vec in basis:
            for bit, M in ((0, M0), (1, M1)):
                nv = mmul([vec], M)[0]
                q = dict(p); q[v] = bit
                e = express(nv, [x[1] for x in nb])
                if e is None: nb.append((q, nv))
                else: rels.append((q, [nb[i][0] for i in e]))
        # relations refer to assignments of the same prefix: resolve now
        basis = nb
        if not basis:
            return pit(B)                    # A is zero
    for q, rhs in rels:
        if not pit([x for x in (dsum([s.restrict(a) for a in [q] + rhs]) for s in B) if x is not None]):
            return False
    q, vec = basis[0]
    assert len(basis) == 1 and vec == [1]
    return sum(s.ev(q) for s in B) & 1 == 1

def brute(terms):
    V = sorted(set(v for t in terms for v in t.order))
    return all(sum_ev(terms, dict(zip(V, x))) == 0 for x in itertools.product((0, 1), repeat=len(V)))

def in_order(bits, n, order, w):
    """Width-w program of the table in the given order, or None."""
    vs = list(range(n))
    tab = {x: bits[i] for i, x in enumerate(itertools.product((0, 1), repeat=n))}
    piv = []
    for i in range(n + 1):
        S = sorted(order[:i]); Bv = [v for v in vs if v not in S]
        r, rows, cols, Pinv = lemma_a(tab, vs, S, w)
        if r > w or r == 0: return None
        piv.append(([dict(zip(S, a)) for a in rows], [dict(zip(Bv, b)) for b in cols], Pinv))
    layers = []
    for i in range(n):
        j = order[i]; rows0 = piv[i][0]; rows1, cols1, Pinv1 = piv[i + 1]
        Ms = []
        for bit in (0, 1):
            M = []
            for a in rows0:
                y = []
                for b in cols1:
                    asg = dict(a); asg[j] = bit; asg.update(b)
                    y.append(tab[tuple(asg[v] for v in vs)])
                M.append([sum(y[h] & Pinv1[h][l] for h in range(len(y))) & 1 for l in range(len(rows1))])
            Ms.append(M)
        layers.append(tuple(Ms))
    return Term(order, layers, 1)

def rand_prog(n, w, rng):
    order = list(range(n)); rng.shuffle(order)
    dims = [1] + [rng.randint(1, w) for _ in range(n - 1)] + [1]
    layers = [tuple([[rng.randrange(2) for _ in range(dims[i + 1])] for _ in range(dims[i])] for _ in (0, 1)) for i in range(n)]
    return Term(order, layers, 1)

if __name__ == "__main__":
    rng = random.Random(2570)
    # (a) identically zero sums: the same function in two / three different orders
    za = zb = 0; ctrl = 0
    while za < 40:
        n = rng.choice((5, 6)); bits, perm = random_obdd(n, 2, rng)
        if sum(bits) in (0, 1 << n): continue
        A = in_order(bits, n, perm, 2)
        if A is None: continue
        o2 = list(range(n)); rng.shuffle(o2)
        if o2 == perm: continue
        Bp = in_order(bits, n, o2, 3)
        if Bp is None: continue
        assert brute([A, Bp]) and pit([A, Bp]) and pit([Bp, A]); za += 1
        # control: flip one entry of one layer of B
        i = rng.randrange(n); M0, M1 = Bp.layers[i]
        M0 = [r[:] for r in M0]; M0[0][0] ^= 1
        C = Term(Bp.order, Bp.layers[:i] + [(M0, M1)] + Bp.layers[i + 1:], 1)
        assert pit([A, C]) == brute([A, C]); ctrl += (not brute([A, C]))
    while zb < 25:
        # c = 3: f = g + h with g, h of width <= 2 in their own orders, f in a third order
        n = 5
        g, pg = random_obdd(n, 2, rng); h, ph = random_obdd(n, 2, rng)
        f = [x ^ y for x, y in zip(g, h)]
        if not any(g) or not any(h) or not any(f): continue
        G = in_order(g, n, pg, 2); H = in_order(h, n, ph, 2)
        if G is None or H is None: continue
        best = None
        for o in itertools.permutations(range(n)):
            F = in_order(f, n, list(o), 3)
            if F is not None and list(o) not in (pg, ph): best = F; break
        if best is None: continue
        for trip in ([best, G, H], [G, best, H], [H, G, best]):
            assert brute(trip) and pit(trip)
        zb += 1
    print("PIT (a): zero sums recognised: c=2: %d (both roles of A), c=3: %d (three roles of A); one-entry mutations: pit = brute force in 40 of 40, of which nonzero: %d" % (za, zb, ctrl))
    # (b) random sums, mostly nonzero
    agree = 0; zeros = 0
    for _ in range(300):
        n = rng.choice((3, 4, 5)); c = rng.choice((1, 2, 3))
        ts = [rand_prog(n, 2, rng) for _ in range(c)]
        if rng.random() < 0.3 and c >= 2: ts[-1] = ts[0]          # forces cancellation of two terms
        b = brute(ts); assert pit(ts) == b; agree += 1; zeros += b
    print("PIT (b): random sums of c <= 3 programs of width <= 2 with random orders: pit = brute force in %d of 300 (%d zero)" % (agree, zeros))
    print("largest width met inside the recursion:", MAXW[0])
