#!/usr/bin/env python3
"""Audit run 349 (row 26c-5za, pass 2): circuit-level test of the halving reduction of
proofs/CLIQUE_NEGATION_LIMITED_CLAUDE.md Section 1 (round 1117, R255).

Written from the statement only. Explicit circuits over {AND2, OR2, NOT} with real NOT gates (any fan-out,
NOT gates reading NOT gates) computing CLIQUE(v, k) are built from a monotone DNF by function-preserving
rewrites.  The step of Section 1 is then executed ON THE CIRCUIT: first NOT gate in topological order, wire B,
vertex set S of floor(|U|/2) current vertices, case A (some k-free h inside S with B(h) = 1: fix the pairs
meeting S to h, NOT := 0, output AND B) or case B (fix the pairs not inside S to 0, NOT := 1, output OR B).
After every step the truth table of the circuit on ALL assignments is compared with CLIQUE_k on the surviving
vertices; the NOT count must drop by exactly one and the gate count grow by at most ... (NOT removed, one
gate added: no growth in gates counted with the NOT; the note's bound is size + 1).
Negative control: the same step applied to a NOT gate whose input wire is not monotone.

Usage: python3 audit_routeB_r1117_halving_circuit_pass2.py [runs per parameter set, default 150] [seed]
"""
import sys, random, itertools

def pairs_of(v):
    return [(a, b) for a in range(v) for b in range(a + 1, v)]

class Ctx:
    def __init__(self, v, k):
        self.v, self.k = v, k
        self.pairs = pairs_of(v)
        self.pid = {p: i for i, p in enumerate(self.pairs)}
        self.P = len(self.pairs)
        self.N = 1 << self.P
        self.full = (1 << self.N) - 1
        # truth table of variable i: bit x of the integer is the value at assignment x
        self.var = []
        for i in range(self.P):
            block = ((1 << (1 << i)) - 1) << (1 << i)       # pattern 0..01..1 of period 2^(i+1)
            period = 1 << (i + 1)
            t = 0
            reps = self.N // period
            # build by doubling
            t = block
            width = period
            while width < self.N:
                t |= t << width
                width *= 2
            self.var.append(t)
    def clique_tt(self, U):
        """truth table (on all assignments) of: the graph restricted to U has a k-clique"""
        t = 0
        for Q in itertools.combinations(sorted(U), self.k):
            m = self.full
            for a, b in itertools.combinations(Q, 2):
                m &= self.var[self.pid[(a, b)]]
            t |= m
        return t

def evaluate(ctx, gates):
    tt = []
    for g in gates:
        op = g[0]
        if op == 'in':
            tt.append(ctx.var[g[1]])
        elif op == 'const':
            tt.append(ctx.full if g[1] else 0)
        elif op == 'and':
            tt.append(tt[g[1]] & tt[g[2]])
        elif op == 'or':
            tt.append(tt[g[1]] | tt[g[2]])
        elif op == 'not':
            tt.append(ctx.full ^ tt[g[1]])
    return tt

def base_circuit(ctx, rng):
    gates = [('in', i) for i in range(ctx.P)]
    terms = []
    subsets = list(itertools.combinations(range(ctx.v), ctx.k))
    rng.shuffle(subsets)
    for Q in subsets:
        ws = [ctx.pid[p] for p in itertools.combinations(Q, 2)]
        rng.shuffle(ws)
        while len(ws) > 1:
            a = ws.pop(rng.randrange(len(ws))); b = ws.pop(rng.randrange(len(ws)))
            gates.append(('and', a, b)); ws.append(len(gates) - 1)
        terms.append(ws[0])
    while len(terms) > 1:
        a = terms.pop(rng.randrange(len(terms))); b = terms.pop(rng.randrange(len(terms)))
        gates.append(('or', a, b)); terms.append(len(gates) - 1)
    return gates          # output = last gate

def rewrite(gates, u, new, out):
    """insert the gates `new` (indices relative: -1 = u, -2 - j = an existing index j <= u, j >= 0 = j-th new gate)
    right after position u; every later reference to u goes to the last new gate. Returns (gates, out)."""
    n = len(new)
    res = list(gates[:u + 1])
    base = u + 1
    def loc(r):
        if r == -1: return u
        if r <= -2: return -2 - r
        return base + r
    for g in new:
        res.append((g[0],) + tuple(loc(r) for r in g[1:]))
    last = base + n - 1
    def rem(r):
        if r == u: return last
        return r + n if r > u else r
    for g in gates[u + 1:]:
        if g[0] in ('in', 'const'): res.append(g)
        else: res.append((g[0],) + tuple(rem(r) for r in g[1:]))
    return res, rem(out)

def add_nots(ctx, gates, out, T, rng):
    while sum(1 for g in gates if g[0] == 'not') < T:
        u = rng.randrange(ctx.P, len(gates))
        w = -2 - rng.randrange(0, u + 1)
        kind = rng.randrange(4)
        left = T - sum(1 for g in gates if g[0] == 'not')
        if kind == 1 and left < 2: kind = 0
        if kind == 0:   # (u and w) or (u and not w)
            new = [('and', -1, w), ('not', w), ('and', -1, 1), ('or', 0, 2)]
        elif kind == 1: # not not u
            new = [('not', -1), ('not', 0)]
        elif kind == 2: # (u or w) and (u or not w)
            new = [('or', -1, w), ('not', w), ('or', -1, 1), ('and', 0, 2)]
        else:           # u and (w or not w)   (fan-out of w, NOT feeding an OR)
            new = [('not', w), ('or', w, 0), ('and', -1, 1)]
        gates, out = rewrite(gates, u, new, out)
    return gates, out

def nots(gates): return [i for i, g in enumerate(gates) if g[0] == 'not']
def size(gates): return sum(1 for g in gates if g[0] in ('and', 'or', 'not'))

def is_monotone_wire(gates, i):
    seen, st = set(), [i]
    while st:
        j = st.pop()
        if j in seen: continue
        seen.add(j)
        g = gates[j]
        if g[0] == 'not': return False
        if g[0] in ('and', 'or'): st.extend(g[1:])
    return True

def kfree(ctx, edges):
    es = set(edges)
    verts = sorted({x for e in es for x in e})
    for Q in itertools.combinations(verts, ctx.k):
        if all(p in es for p in itertools.combinations(Q, 2)): return False
    return True

def step(ctx, gates, out, U, fixed, rng, which=None, mode=None):
    """one halving step. fixed: dict pair index -> constant already substituted. Returns new state and the case."""
    ng = nots(gates)[0] if which is None else which
    B = gates[ng][1]
    U = sorted(U)
    S = set(rng.sample(U, len(U) // 2))
    inside = [p for p in itertools.combinations(sorted(S), 2)]
    tt = evaluate(ctx, gates)
    # assignment index of the graph h (pairs inside S as in h, all other pairs 0; substituted pairs are constants anyway)
    wit = []
    for r in range(len(inside) + 1):
        for h in itertools.combinations(inside, r):
            if (mode == 'badh') == kfree(ctx, h): continue
            x = sum(1 << ctx.pid[p] for p in h)
            if (tt[B] >> x) & 1: wit.append(h)
    gates = list(gates)
    if mode == 'forceB' and wit: wit = []
    elif mode == 'forceB': return None
    if mode == 'badh' and not wit: return None
    if wit:
        h = set(rng.choice(wit))
        for p in itertools.combinations(U, 2):
            if p[0] in S or p[1] in S:
                c = 1 if p in h else 0
                gates[ctx.pid[p]] = ('const', c); fixed[ctx.pid[p]] = c
        gates[ng] = ('const', 0)
        gates.append(('and', out, B))
        return gates, len(gates) - 1, [x for x in U if x not in S], 'A'
    for p in itertools.combinations(U, 2):
        if not (p[0] in S and p[1] in S):
            gates[ctx.pid[p]] = ('const', 0); fixed[ctx.pid[p]] = 0
    gates[ng] = ('const', 1)
    gates.append(('or', out, B))
    return gates, len(gates) - 1, sorted(S), 'B'

def run(v, k, T, runs, rng, control=False):
    ctx = Ctx(v, k)
    stats = {'A': 0, 'B': 0, 'fail': 0, 'steps': 0, 'ctl_fail': 0, 'ctl': 0, 'maxsize': 0, 'nonmono_first': 0}
    target0 = ctx.clique_tt(range(v))
    for _ in range(runs):
        gates = base_circuit(ctx, rng); out = len(gates) - 1
        gates, out = add_nots(ctx, gates, out, T, rng)
        assert evaluate(ctx, gates)[out] == target0, 'generator broken'
        s0 = size(gates); stats['maxsize'] = max(stats['maxsize'], s0)
        U = list(range(v)); fixed = {}
        if control:
            which = None
            if control == 'nonmono':
                bad = [i for i in nots(gates) if not is_monotone_wire(gates, gates[i][1])]
                if not bad: continue
                which = rng.choice(bad)
            res = step(ctx, gates, out, U, {}, rng, which=which, mode=control)
            if res is None: continue
            g2, o2, U2, _ = res
            stats['ctl'] += 1
            if evaluate(ctx, g2)[o2] != ctx.clique_tt(U2): stats['ctl_fail'] += 1
            continue
        t = 0
        while nots(gates):
            first = nots(gates)[0]
            if not is_monotone_wire(gates, gates[first][1]): stats['nonmono_first'] += 1
            n_before = len(nots(gates))
            gates, out, U, case = step(ctx, gates, out, U, fixed, rng)
            t += 1; stats['steps'] += 1; stats[case] += 1
            ok = evaluate(ctx, gates)[out] == ctx.clique_tt(U)
            ok = ok and len(nots(gates)) == n_before - 1 and size(gates) <= s0 + t
            ok = ok and len(U) >= v >> t
            if not ok: stats['fail'] += 1
        # final circuit is NOT-free: monotone circuit for CLIQUE(|U|, k) with |U| >= floor(v / 2^T)
    return stats

if __name__ == '__main__':
    runs = int(sys.argv[1]) if len(sys.argv) > 1 else 150
    rng = random.Random(int(sys.argv[2]) if len(sys.argv) > 2 else 349)
    for (v, k, T) in [(4, 2, 2), (5, 2, 3), (5, 3, 2), (6, 3, 1), (6, 3, 3), (6, 3, 5), (6, 4, 2), (7, 3, 2)]:
        r = runs
        s = run(v, k, T, r, rng)
        print('v=%d k=%d NOT=%d runs=%d: steps %d (case A %d, case B %d), failures %d, first NOT wire non-monotone %d, max size %d'
              % (v, k, T, r, s['steps'], s['A'], s['B'], s['fail'], s['nonmono_first'], s['maxsize']), flush=True)
    names = {'forceB': 'case B applied although a case A witness h exists',
             'badh': 'case A with an h that is not k-clique-free',
             'nonmono': 'step applied to a NOT gate whose input wire is not monotone'}
    for control in ('forceB', 'badh', 'nonmono'):
        for (v, k, T) in [(5, 2, 3), (6, 3, 4), (7, 3, 3)]:
            s = run(v, k, T, runs, rng, control=control)
            print('NEGATIVE CONTROL v=%d k=%d NOT=%d, %s: %d of %d wrong'
                  % (v, k, T, names[control], s['ctl_fail'], s['ctl']), flush=True)
