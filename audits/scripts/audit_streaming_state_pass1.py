#!/usr/bin/env python3
"""Audit pass 1 of proofs/HARDNESS_MAGNIFICATION_EXACT_MCSP_STREAMING_STATE_THRESHOLD_CHATGPT.md.
T1 Section 2: the depth-first code of a trimmed fan-in-2 circuit: exactly j-1 discovery slots, code length
   (j+1) ceil(log2(m+j+2)) + 6j bits (B2: 4 type bits per gate, 2j discovery bits), decoder recovers the function.
T2 Section 3: parameters k, t, d, P for s = 2^e; selector circuit built and evaluated at toy size.
T3 Section 4: splice injectivity on a periodic family (toy), alpha(G) >= v^2/(v+2e) on random graphs (greedy),
   exponent arithmetic of (4), midpoint multiplexer.
T4 Section 5: prefix-representative automaton with |E|+1 states decides membership (toy family)."""
import random, itertools
from math import log2, ceil, floor
random.seed(20261214)

# ---------- T1
def rand_circuit(m, j):
    """gates 0..j-1 in topological order, gate j-1 is the output; every gate in the cone of the output."""
    while True:
        g = []
        for i in range(j):
            preds = [random.choice([('x', random.randrange(m + 2))] + [('g', random.randrange(i))] * 3 if i else [('x', random.randrange(m + 2))]) for _ in range(2)]
            g.append((random.randrange(16), preds[0], preds[1]))
        seen = set(); st = [j - 1]
        while st:
            v = st.pop()
            if v in seen: continue
            seen.add(v)
            for kind, idx in g[v][1:]:
                if kind == 'g': st.append(idx)
        if len(seen) == j: return g
def evalc(m, g, out):
    tt = []
    for a in range(2 ** m):
        x = [(a >> i) & 1 for i in range(m)] + [0, 1]
        val = {}
        def ev(v):
            if v in val: return val[v]
            t, p, q = g[v]
            pv = x[p[1]] if p[0] == 'x' else ev(p[1]); qv = x[q[1]] if q[0] == 'x' else ev(q[1])
            val[v] = (t >> (2 * pv + qv)) & 1
            return val[v]
        tt.append(ev(out))
    return tuple(tt)
def encode(m, g):
    j = len(g); W = ceil(log2(m + j + 2)); bits = []; idx = {}; disc = [0]
    def emit(v, w):
        bits.extend((v >> i) & 1 for i in range(w))
    def visit(v):
        idx[v] = len(idx); emit(g[v][0], 4)
        for kind, t in g[v][1:]:
            if kind == 'g' and t not in idx:
                bits.append(1); disc[0] += 1; visit(t)
            else:
                bits.append(0); emit(t if kind == 'x' else m + 2 + idx[t], W)
    visit(j - 1)
    assert disc[0] == j - 1
    return bits
def decode(m, j, bits):
    W = ceil(log2(m + j + 2)); pos = [0]; g = {}
    def take(w):
        v = sum(bits[pos[0] + i] << i for i in range(w)); pos[0] += w; return v
    def visit():
        me = len(g); g[me] = None; t = take(4); preds = []
        for _ in range(2):
            if take(1): preds.append(('g', visit()))
            else:
                r = take(W); preds.append(('x', r) if r < m + 2 else ('g', r - m - 2))
        g[me] = (t, preds[0], preds[1]); return me
    visit(); assert pos[0] == len(bits) and len(g) == j
    return [g[i] for i in range(j)]
n1 = 0
for m in (2, 3, 5):
    for j in range(1, 13):
        for _ in range(15):
            c = rand_circuit(m, j); b = encode(m, c)
            assert len(b) == (j + 1) * ceil(log2(m + j + 2)) + 6 * j
            c2 = decode(m, j, b)
            assert evalc(m, c2, 0) == evalc(m, c, j - 1); n1 += 1
print('T1 depth-first code: %d random circuits (m in 2,3,5; j <= 12, with sharing): j-1 discoveries, length (j+1)W + 6j, decoded function equal' % n1)
# leading coefficient: (u+1) log(m+u+2) + 6u + log u  versus  u log u
print('   (log2 s, bound / (s log s)) with m = (log2 s)^2:', [(e, round(((2**e + 1) * log2(e * e + 2**e + 2) + 6 * 2**e + e) / (2**e * e), 3)) for e in (10, 20, 50, 200, 1000)])

# ---------- T2
rows = []
for e in (64, 100, 400, 2000, 100000):
    L = e; k = floor(L - 2 * log2(L)); eta = 4 * (log2(k) / k)        # Lupanov relative error is O(log k / k)
    t = floor((1 - eta) * 2 ** (e - k) * k); d = ceil(log2(t))
    # sizes divided by s:  Lupanov part t (1 + 3 log k / k) 2^k / k, selector 4 * 2^d + d
    lup = t * (1 + 3 * log2(k) / k) / k / 2 ** (e - k); sel = (4 * 2 ** d + d) / 2 ** e
    cap = t / 2 ** (e - k) / L                                        # t 2^k / (s log s)
    Pratio = 2 ** d / 2 ** (e - k) / L                                # P / (s log s)
    rows.append((e, k, t, d, round(lup + sel, 4), round(cap, 4), round(Pratio, 3)))
    assert L ** 2 <= t <= 2 * L ** 3 and 0.5 <= Pratio <= 2
    assert lup + sel <= 1 and 0 < eta < 1
print('T2 Section 3: (log2 s, k, t, d, size/s with Lupanov error 3 log k/k and eta = 4 log k/k, t 2^k/(s log s), P/(s log s)):')
for r in rows: print('   ', r)
assert rows[-1][5] > 0.99 and all(a[5] < b[5] for a, b in zip(rows, rows[1:]))
# selector at toy size: k = 2, t = 5 tables, d = 3
k, t, d = 2, 5, 3
for _ in range(50):
    tabs = [[random.randrange(2) for _ in range(2 ** k)] for _ in range(t)]
    def f(addr, m=8):                         # depends on the last k + d address bits only
        low = addr % 2 ** (k + d); sel, x = low >> k, low % 2 ** k
        return tabs[sel][x] if sel < t else 0
    tt = [f(a) for a in range(256)]; P = 2 ** (k + d)
    assert all(tt[a] == tt[a % P] for a in range(256))
    # any window of length P at a known position determines the table
    for start in random.sample(range(256 - P + 1), 5):
        rec = [None] * P
        for a in range(start, start + P): rec[a % P] = tt[a]
        assert rec == tt[:P]
print('   toy selector family: periodic with period 2^(k+d); every window of length P at a known position recovers the table')

# ---------- T3
m, P = 5, 4; N = 2 ** m
fam = [tuple(bits[a % P] for a in range(N)) for bits in itertools.product((0, 1), repeat=P)]
for a in range(P, N - P + 1):
    sp = {(f[:a] + g[a:]) for f in fam for g in fam}
    assert len(sp) == len(fam) ** 2
print('T3 splice injectivity for every cut in [P, N-P] (N = 32, P = 4, 16 tables): OK')
for _ in range(300):
    v = random.randrange(2, 40); pr = random.random()
    adj = {i: set() for i in range(v)}
    for i in range(v):
        for j2 in range(i):
            if random.random() < pr: adj[i].add(j2); adj[j2].add(i)
    e = sum(len(x) for x in adj.values()) // 2
    live = {i: set(adj[i]) for i in adj}; ind = 0
    while live:
        x = min(live, key=lambda i: len(live[i])); ind += 1
        for y in list(live[x]) + [x]:
            for z in live.pop(y, ()):
                if z in live: live[z].discard(y)
    assert ind * (v + 2 * e) >= v * v
print('   alpha(G) >= v^2/(v+2e): min-degree greedy on 300 random graphs: OK')
# exponent: log alpha >= min(log v - 1, 2 log v - log e - 2)
for gamma in (1.0, 1.5, 1.9):
    for o in (0.01, 0.001):
        lv, le = 1 - o, gamma + o
        assert min(lv, 2 * lv - le) >= 2 - gamma - 3 * o - 1e-12
print('   exponent (4): 2(1-o) - (gamma+o) >= 2 - gamma - 3o: OK')
# midpoint multiplexer in AND/OR/NOT: (NOT b AND f0) OR (b AND f1), 4 gates
for b, f0, f1 in itertools.product((0, 1), repeat=3):
    assert ((1 - b) & f0) | (b & f1) == (f1 if b else f0)
print('   midpoint splice = multiplexer on the top address bit: 2s + 4 gates')

# ---------- T4: representative automaton on a toy 'easy' class (any set E of tables)
N = 8
for _ in range(200):
    Eset = sorted(set(tuple(random.randrange(2) for _ in range(N)) for _ in range(random.randrange(1, 12))))
    for x in itertools.product((0, 1), repeat=N):
        state = 0                                   # index of a representative, or None = failure
        for pos, bit in enumerate(x):
            if state is None: break
            rep = Eset[state]
            cand = [i for i, y in enumerate(Eset) if y[:pos] == rep[:pos] and y[pos] == bit]
            state = cand[0] if cand else None
        assert (state is not None) == (x in set(Eset))
print('T4 Section 5: representative automaton (|E| + 1 states per cut) accepts exactly E: 200 random classes, all 256 inputs')
print('all tests passed')
