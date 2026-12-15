#!/usr/bin/env python3
"""Second AI audit, run 259: proofs/UNIFORM_ACC_BLOCK_MODULE_AND_QUADRATIC_ISOTROPIC_FIBERS_CHATGPT.md
(ChatGPT round 72).  Standard library only.
U1 Theorem B (steps 2 to 4) on explicit gate lists over moduli 2, 3, 6 (M = 6): greedy generating list,
   macroblock signature pairing, invariance of every gate residue computed directly from the gate, control.
U2 Theorem C: exhaustive two-stage partition of the cube for n = 16, with a control (one W' for all cosets).
U3 Proposition D.
"""
import random, itertools
rng = random.Random(7259)
par = lambda x: bin(x).count("1") & 1

# ---------------------------------------------------------------- U1
M = 6
def u1(trial):
    sizes = []
    while sum(sizes) < 50: sizes.append(rng.choice([1, 2, 3]))
    n = sum(sizes); comps = []; s = 0
    for z in sizes: comps.append(list(range(s, s + z))); s += z
    def rand_conjs(k):
        out = set()
        while len(out) < k:
            I = rng.choice(comps); sub = rng.sample(I, rng.randint(1, len(I)))
            out.add(tuple(sorted((v, rng.randint(0, 1)) for v in sub)))
        return sorted(out)
    base = [(6, rand_conjs(40)), (3, rand_conjs(40)), (2, rand_conjs(40))]
    gates = []          # (modulus, [(conj, multiplicity)], additive constant)
    for _ in range(40):
        m = rng.choice([2, 3, 6]); terms = {}
        if m == 6: ks = [rng.randrange(6), 2 * rng.randrange(3), 3 * rng.randrange(2)]
        elif m == 3: ks = [rng.randrange(3), rng.randrange(3), 0]
        else: ks = [rng.randrange(2), 0, rng.randrange(2)]
        for k, (_, cj) in zip(ks, base):
            for c in cj: terms[c] = (terms.get(c, 0) + k) % m
        gates.append((m, [(c, k) for c, k in terms.items() if k], rng.randrange(m)))
    def residue(g, x):
        m, terms, const = g
        return (const + sum(k for c, k in terms if all(x[v] == s for v, s in c))) % m
    comp_of = {v: i for i, I in enumerate(comps) for v in I}
    index = {}; 
    for i, I in enumerate(comps):
        for pat in itertools.product((0, 1), repeat=len(I)): index[(i, pat)] = len(index)
    def row(g):
        m, terms, _ = g; R = [0] * len(index)
        for i, I in enumerate(comps):
            mine = [(c, k) for c, k in terms if comp_of[c[0][0]] == i]
            for pat in itertools.product((0, 1), repeat=len(I)):
                val = dict(zip(I, pat))
                a = sum(k for c, k in mine if all(val[v] == s for v, s in c)) % m
                R[index[(i, pat)]] = (M // m) * a % M
        return tuple(R)
    rows = [row(g) for g in gates]
    span = {tuple([0] * len(index))}; gens = []; sizes_chain = [1]
    for R in rows:
        if R not in span:
            gens.append(R)
            span = {tuple((a + k * b) % M for a, b in zip(v, R)) for v in span for k in range(M)}
            assert len(span) >= 2 * sizes_chain[-1]          # index of a proper subgroup is >= 2
            sizes_chain.append(len(span))
    r = len(gens); assert all(R in span for R in rows) and 2 ** r <= len(span)
    B = 10; blocks = []; cur = []
    for i, I in enumerate(comps):
        cur.append(i)
        if sum(len(comps[j]) for j in cur) >= B: blocks.append(cur); cur = []
    leftover = cur
    partner = []; nsing = 0; nbins = 0
    for blk in blocks:
        vars_ = [v for i in blk for v in comps[i]]; bins = {}
        for pat in itertools.product((0, 1), repeat=len(vars_)):
            val = dict(zip(vars_, pat))
            sig = tuple(sum(G[index[(i, tuple(val[v] for v in comps[i]))]] for i in blk) % M for G in gens)
            bins.setdefault(sig, []).append(pat)
        p = {}
        for sig, lst in bins.items():
            lst.sort()
            for a, b in zip(lst[0::2], lst[1::2]): p[a] = b; p[b] = a
            if len(lst) % 2: nsing += 1
        assert sum(len(l) % 2 for l in bins.values()) <= len(bins) <= M ** r
        nbins = max(nbins, len(bins)); partner.append((vars_, p, bins))
    checks = ctrl = 0
    for _ in range(60):
        x = [rng.randint(0, 1) for _ in range(n)]; y = x[:]; K = 0
        for vars_, p, _ in partner:
            pat = tuple(x[v] for v in vars_)
            if pat in p:
                K += 1
                if rng.randint(0, 1):
                    q = p[pat]; assert p[q] == pat and q != pat
                    for v, b in zip(vars_, q): y[v] = b
        assert all(residue(g, x) == residue(g, y) for g in gates); checks += len(gates)
        # control: move one block to a pattern of another signature: some gate residue must change
        vars_, p, bins = rng.choice(partner); pat = tuple(x[v] for v in vars_)
        if len(bins) > 1:
            mysig = [s for s, l in bins.items() if pat in l][0]
            other = rng.choice([s for s in bins if s != mysig]); z = x[:]
            for v, b in zip(vars_, bins[other][0]): z[v] = b
            assert any(residue(g, x) != residue(g, z) for g in gates); ctrl += 1
    return n, len(span), r, nbins, nsing, len(blocks), checks, ctrl
tot = [u1(t) for t in range(6)]
print("U1 Theorem B: instances", len(tot), " n", [t[0] for t in tot], " |module|", [t[1] for t in tot],
      " generators r", [t[2] for t in tot], " max bins per block", [t[3] for t in tot],
      " residue equalities", sum(t[6] for t in tot), "all hold; controls (other signature changes a residue)",
      sum(t[7] for t in tot), "all detected")

# ---------------------------------------------------------------- U2
def make_q(n):
    A = [0] * n
    for i in range(n):
        for j in range(i + 1, n):
            if rng.randint(0, 1): A[i] |= 1 << j
    return A, rng.getrandbits(n)
def qval(q, x):
    A, b = q; s = par(b & x); i = 0; y = x
    while y:
        if y & 1: s ^= par(A[i] & x)
        y >>= 1; i += 1
    return s
def polar(q, u, v): return qval(q, u ^ v) ^ qval(q, u) ^ qval(q, v)
def nullvec(imgs_of, positions):
    """nonzero combination c of the unit vectors at `positions` with image 0; imgs_of(bitvector) -> int"""
    piv = {}
    for p in positions:
        comb = 1 << p; img = imgs_of(comb)
        while img:
            lead = img.bit_length()
            if lead in piv: i2, c2 = piv[lead]; img ^= i2; comb ^= c2
            else: piv[lead] = (img, comb); break
        if img == 0: return comb
    raise AssertionError("no null vector")
def u2(n, r, L, B, control=False):
    assert B == r * (L - 1) + 1 and L * B <= n
    qs = [make_q(n) for _ in range(r)]
    vs = []
    for j in range(L):
        pos = list(range(j * B, (j + 1) * B)); prev = list(vs)
        def img(c, prev=prev):
            out = 0
            for vi in prev:
                for q in qs: out = (out << 1) | polar(q, vi, c)
            return out
        vs.append(nullvec(img, pos))
    for i in range(L):
        assert vs[i] and vs[i] >> (i * B) < (1 << B) and vs[i] & ((1 << (i * B)) - 1) == 0
        for j in range(L):
            for q in qs: assert polar(q, vs[i], vs[j]) == 0
    K = L // (r + 1); lowbit = lambda v: v & -v
    cache = {}
    def stage2(x0):
        if x0 not in cache:
            coef = [[qval(q, v) ^ polar(q, x0, v) for q in qs] for v in vs]
            ws = []
            for l in range(K):
                grp = list(range(l * (r + 1), (l + 1) * (r + 1)))
                c = nullvec(lambda comb: int("".join(str(sum(coef[j][h] for j in grp if comb >> j & 1) & 1)
                                                      for h in range(r)), 2), grp)
                w = 0
                for j in grp:
                    if c >> j & 1: w ^= vs[j]
                ws.append(w)
            cache[x0] = (coef, ws)
        return cache[x0]
    fib = {}; bad = 0; x0_fixed = None
    for x in range(1 << n):
        x0 = x
        for v in vs:
            if x0 & lowbit(v): x0 ^= v
        if x0_fixed is None: x0_fixed = x0
        coef, ws = stage2(x0_fixed if control else x0)
        x1 = x
        for w in ws:
            if x1 & lowbit(w): x1 ^= w
        fib[x1] = fib.get(x1, 0) + 1
        vals = [qval(q, x) for q in qs]
        if vals != [qval(q, x1) for q in qs]: bad += 1
        if not control and x == x0 ^ vs[0] ^ vs[-1]:      # affine formula on the coset, spot check
            assert vals == [qval(q, x0) ^ coef[0][h] ^ coef[-1][h] for h, q in enumerate(qs)]
    for x0, (coef, ws) in cache.items():
        assert len(ws) == K and all(ws) and all(ws[a] & ws[b] == 0 for a in range(K) for b in range(a))
    sizes = set(fib.values())
    return K, len(fib), sizes, bad, len(cache)
for (n, r, L, B) in [(16, 1, 4, 4), (16, 2, 3, 5), (16, 1, 2, 2), (18, 2, 3, 5)]:
    K, nf, sizes, bad, nc = u2(n, r, L, B)
    assert bad == 0 and sizes == {1 << K} and nf == 1 << (n - K)
    print("U2 Theorem C exhaustive: n", n, "r", r, "L", L, "B", B, "K", K, " fibers", nf, "all of size", 1 << K,
          " every q_h constant on every fiber;  distinct second-stage bases used:", nc)
Kc, nfc, sizesc, badc, _ = u2(16, 1, 4, 4, control=True)
print("U2 control (W' of one coset used for all cosets): points whose q-value differs from the representative:", badc)
assert badc > 0

# ---------------------------------------------------------------- U3
for n in (4, 8, 12):
    def q(x): return sum(((x >> 4 * j) ^ (x >> (4 * j + 1))) & ((x >> (4 * j + 2)) ^ (x >> (4 * j + 3))) & 1
                         for j in range(n // 4)) & 1
    full = (1 << n) - 1
    f = [x ^ (full if q(x) else 0) for x in range(1 << n)]
    assert sorted(f) == list(range(1 << n)) and all(f[f[x]] == x for x in range(1 << n))
    assert all(q(x) == q(x ^ full) for x in range(1 << n))
    dens = sum(1 for x in range(1 << n) if f[x] & 3) / 2 ** n
    assert dens == 0.75
    # coefficient vectors of f_i = x_i + q: linear parts are the unit vectors, hence rank n
print("U3 Proposition D: n = 4, 8, 12: f is a bijective involution, q invariant under complement, OR(f_1, f_2) has density 3/4")
