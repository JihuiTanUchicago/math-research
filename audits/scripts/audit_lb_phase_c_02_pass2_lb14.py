#!/usr/bin/env python3
"""Audit pass 2 of proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_02.md, LB14, p = 3.

Part 1 (binary): random decompositions Q = T12 + T13 + T14 over F_2 with
components that are NOT translation invariant; every inequality of the
proof is checked separately: e_i >= (d_i^2/r_i - d_i)/2, sum e_i = 2Z,
sum d_i >= N, Z >= (N^2/R - N)/4.
Part 2 (Fourier-charge version over K = F_4, which contains the cube roots
of unity): random and greedily improved decompositions of the Fourier
transform of Q with components carrying arbitrary charges; check
N <= sum s_i r_i and that a nonzero charge never occurs in one component only.
Usage: python3 audit_lb_phase_c_02_pass2_lb14.py
"""
import itertools, random
random.seed(20261218)
p = 3; N = 9
POS = list(itertools.product(range(p), repeat=4))
CODE = {(a, b, (a + b) % p, (a + 2 * b) % p) for a in range(p) for b in range(p)}
SPLIT = {0: ((0, 1), (2, 3)), 1: ((0, 2), (1, 3)), 2: ((0, 3), (1, 2))}
PAIRS = list(itertools.product(range(p), repeat=2))

# ---------- F_4 ----------
MUL = [[0, 0, 0, 0], [0, 1, 2, 3], [0, 2, 3, 1], [0, 3, 1, 2]]
INV = [0, 1, 3, 2]
def rank4(M):
    M = [r[:] for r in M]; r = 0
    for c in range(len(M[0])):
        pv = next((i for i in range(r, len(M)) if M[i][c]), None)
        if pv is None: continue
        M[r], M[pv] = M[pv], M[r]
        iv = INV[M[r][c]]; M[r] = [MUL[iv][x] for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c]:
                f = M[i][c]; M[i] = [x ^ MUL[f][y] for x, y in zip(M[i], M[r])]
        r += 1
    return r

def flat(T, i):
    (a, b), (c, d) = SPLIT[i]
    M = [[0] * 9 for _ in range(9)]
    for pos, v in T.items():
        if v: M[PAIRS.index((pos[a], pos[b]))][PAIRS.index((pos[c], pos[d]))] = v
    return M

def rank_one(i, field):
    (a, b), (c, d) = SPLIT[i]
    u = [random.randrange(field) if random.random() < 0.4 else 0 for _ in PAIRS]
    v = [random.randrange(field) if random.random() < 0.4 else 0 for _ in PAIRS]
    T = {}
    for x, rp in enumerate(PAIRS):
        for y, cp in enumerate(PAIRS):
            w = MUL[u[x]][v[y]]
            if w:
                pos = [0] * 4; pos[a], pos[b] = rp; pos[c], pos[d] = cp
                T[tuple(pos)] = w
    return T

def add(*Ts):
    out = {}
    for T in Ts:
        for k, v in T.items():
            out[k] = out.get(k, 0) ^ v
    return {k: v for k, v in out.items() if v}

# ---------- Part 1 ----------
Q = {c: 1 for c in CODE}
stats = {"trials": 0, "R<N": 0, "minR": 99, "tight_e": 0}
for trial in range(4000):
    mode = trial % 4
    comps = {}
    for i in (1, 2):
        parts = []
        if mode >= 1:   # a piece of the code itself
            parts.append({c: 1 for c in CODE if random.random() < (0.3 if mode < 3 else 0.6)})
        for _ in range(random.randrange(0, 3) if mode != 2 else 0):
            parts.append(rank_one(i, 2))
        comps[i] = add(*parts)
    comps[0] = add(Q, comps[1], comps[2])
    assert add(comps[0], comps[1], comps[2]) == Q
    r = [rank4(flat(comps[i], i)) for i in range(3)]
    d = [sum(1 for k in comps[i] if k in CODE) for i in range(3)]
    e = [sum(1 for k in comps[i] if k not in CODE) for i in range(3)]
    Z = len({k for i in range(3) for k in comps[i] if k not in CODE})
    R = sum(r)
    for i in range(3):
        if r[i] == 0: assert d[i] == 0 and e[i] == 0
        else:
            assert 2 * e[i] * r[i] >= d[i] * d[i] - d[i] * r[i], (r, d, e)
            if 2 * e[i] * r[i] == d[i] * d[i] - d[i] * r[i] and e[i] > 0: stats["tight_e"] += 1
    assert sum(e) == 2 * Z and sum(d) >= N and R > 0
    assert 4 * Z * R >= N * N - N * R
    stats["trials"] += 1; stats["minR"] = min(stats["minR"], R)
    if R < N: stats["R<N"] += 1
print("part 1 (binary, p = 3):", stats)

# ---------- Part 2 ----------
def charge(k):  # sum k_i l_i in (F_3^2)^*, l = (1,0),(0,1),(1,1),(1,2)
    return ((k[0] + k[2] + k[3]) % 3, (k[1] + k[2] + 2 * k[3]) % 3)
Qh = {k: 1 for k in POS if charge(k) == (0, 0)}
assert len(Qh) == N
for i in range(3):
    (a, b), (c, d) = SPLIT[i]
    assert len({charge(tuple(x if j in (a, b) else 0 for j, x in enumerate(k))) for k in POS}) == 9  # row charge bijective

def score(comps):
    s = [len({charge(k) for k in comps[i]}) for i in range(3)]
    r = [rank4(flat(comps[i], i)) for i in range(3)]
    return sum(x * y for x, y in zip(s, r)), s, r

def check(comps):
    assert add(*comps.values()) == Qh
    sc, s, r = score(comps)
    assert sc >= N, (s, r)
    assert max(s) * sum(r) >= N
    ch = [{charge(k) for k in comps[i]} for i in range(3)]
    for i in range(3):
        for c in ch[i]:
            if c != (0, 0): assert any(c in ch[j] for j in range(3) if j != i)
    return sc, s, r

best = (99, None, None); cnt = 0; hist = {}
for trial in range(3000):
    comps = {}
    for i in (1, 2):
        parts = [{k: random.randrange(1, 4) for k in Qh if random.random() < random.choice((0, 0.3, 0.7))}]
        for _ in range(random.randrange(0, 3)):
            parts.append(rank_one(i, 4))
        if random.random() < 0.5:   # a few arbitrary entries of arbitrary charge
            for _ in range(random.randrange(1, 4)):
                parts.append({random.choice(POS): random.randrange(1, 4)})
        comps[i] = add(*parts)
    comps[0] = add(Qh, comps[1], comps[2])
    sc, s, r = check(comps); cnt += 1; hist[sc] = hist.get(sc, 0) + 1
    if sc < best[0]: best = (sc, s, r)
# greedy descent on single entries, from many starts
gmin = 99
for start in range(40):
    comps = {1: {k: random.randrange(1, 4) for k in Qh if random.random() < 0.5},
             2: {random.choice(POS): random.randrange(1, 4) for _ in range(random.randrange(0, 5))}}
    comps[0] = add(Qh, comps[1], comps[2])
    cur = check(comps)[0]
    for step in range(150):
        i = random.choice((1, 2)); k = random.choice(POS); v = random.randrange(1, 4)
        new = dict(comps); new[i] = add(comps[i], {k: v}); new[0] = add(Qh, new[1], new[2])
        sc = check(new)[0]; cnt += 1
        if sc <= cur: comps, cur = new, sc
    gmin = min(gmin, cur)
print("part 2 (Fourier, F_4, p = 3): %d decompositions checked, min of sum s_i r_i: random %d %s, greedy %d (bound N = 9)"
      % (cnt, best[0], best[1:], gmin))
print("  smallest values of sum s_i r_i seen in the random part:", sorted(hist.items())[:5])
