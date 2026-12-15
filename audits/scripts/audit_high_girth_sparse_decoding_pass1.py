#!/usr/bin/env python3
"""Audit pass 1 of proofs/HARDNESS_MAGNIFICATION_HIGH_GIRTH_SPARSE_DECODING_CHATGPT.md (ChatGPT round 41).
Standard library only. Tests:
 S1 girth of the test graphs (Heawood 6, Tutte-Coxeter 8)
 S2 inequality behind (2): Pr[uniform w-subset of edges has zero boundary] <= 1/binom(E-w+a, a), a = floor(g/3),
    exhaustively through the cycle space; and the 'at most one completion' statement on random exposures
 S3 the decoder of Section 3 (odd list, real-edge paths of length <= t, subset DP, cancellation) against a brute
    force table, on all supports of size <= t and on random heavier inputs, with padded edges
 S4 the compaction tree of Section 3 (b): functional check (including overweight inputs) and the cost recurrence
 S5 guard inequality of Section 4 against the exact hypergeometric tail
 S6 translated balls: one-sided acceptance of [|x|=1 or |x|=n] on the test graph, exact false-accept sets
"""
import itertools, random, math, sys
from fractions import Fraction
random.seed(41)

def heawood():
    E = []
    for l in range(7):
        for d in (0, 1, 3):
            E.append(((l + d) % 7, 7 + l))
    return 14, E

def tutte_coxeter():
    pts = list(itertools.combinations(range(6), 2))
    pid = {p: i for i, p in enumerate(pts)}
    lines = []
    def pm(rest):
        if not rest:
            yield []
            return
        a = rest[0]
        for b in rest[1:]:
            r = [x for x in rest if x not in (a, b)]
            for m in pm(r):
                yield [(a, b)] + m
    for m in pm(list(range(6))):
        lines.append(m)
    assert len(lines) == 15
    E = []
    for j, m in enumerate(lines):
        for p in m:
            E.append((pid[p], 15 + j))
    return 30, E

def girth(nv, E):
    adj = [[] for _ in range(nv)]
    for u, v in E:
        adj[u].append(v); adj[v].append(u)
    best = 10 ** 9
    for s in range(nv):
        dist = {s: 0}; par = {s: -1}; q = [s]
        for u in q:
            for v in adj[u]:
                if v not in dist:
                    dist[v] = dist[u] + 1; par[v] = u; q.append(v)
                elif par[u] != v:
                    best = min(best, dist[u] + dist[v] + 1)
    return best

def boundary_masks(nv, E):
    return [(1 << u) | (1 << v) for u, v in E]

def cycle_space(nv, E):
    # basis of the kernel of the boundary map, as edge bitmasks
    bm = boundary_masks(nv, E)
    piv = {}
    ker = []
    for e, b in enumerate(bm):
        v = b; comb = 1 << e
        while v:
            h = v.bit_length() - 1
            if h in piv:
                v ^= piv[h][0]; comb ^= piv[h][1]
            else:
                piv[h] = (v, comb); break
        if v == 0:
            ker.append(comb)
    return ker

def S1S2():
    for name, (nv, E), g in (("Heawood", heawood(), 6), ("Tutte-Coxeter", tutte_coxeter(), 8)):
        assert girth(nv, E) == g, name
        ker = cycle_space(nv, E)
        ne = len(E)
        assert len(ker) == ne - nv + 1
        cnt = [0] * (ne + 1)
        # Gray-code enumeration of the cycle space
        cur = 0
        cnt[0] += 1
        for i in range(1, 1 << len(ker)):
            cur ^= ker[(i & -i).bit_length() - 1]
            cnt[bin(cur).count("1")] += 1
        assert all(cnt[w] == 0 for w in range(1, g))
        a = g // 3
        worst = Fraction(0)
        for w in range(g, ne + 1):
            p = Fraction(cnt[w], math.comb(ne, w))
            bound = Fraction(1, math.comb(ne - w + a, a))
            assert p <= bound, (name, w, p, bound)
            if bound > 0:
                worst = max(worst, p / bound)
        # at most one completion
        bm = boundary_masks(nv, E)
        for _ in range(300):
            w = random.randint(g, min(ne, 14))
            ex = random.sample(range(ne), w - a)
            b0 = 0
            for e in ex: b0 ^= bm[e]
            rest = [e for e in range(ne) if e not in ex]
            nco = 0
            for comp in itertools.combinations(rest, a):
                b = b0
                for e in comp: b ^= bm[e]
                if b == 0: nco += 1
            assert nco <= 1
        print("S1 %s: %d vertices, %d edges, girth %d; S2 zero-boundary counts by weight checked for w = %d..%d against 1/binom(E-w+a,a), a = %d (max ratio %.3f); at most one completion on 300 random exposures" % (name, nv, ne, g, g, ne, a, float(worst)))

class Dec:
    """Decoder of Section 3. Edges are slots at vertices; rho[e] < nreal marks a real edge with input index rho[e]."""
    def __init__(self, nv, E, rho, nreal, t):
        self.nv, self.E, self.rho, self.nreal, self.t = nv, E, rho, nreal, t
        self.inc = [[] for _ in range(nv)]
        for e, (u, v) in enumerate(E):
            self.inc[u].append(e); self.inc[v].append(e)
        self.calls = 0
    def other(self, e, u):
        a, b = self.E[e]
        return b if a == u else a
    def paths_from(self, u):
        # all walks of length <= t by slot sequences, real edges only; keep one shortest per end vertex
        best = {}
        stack = [(u, [])]
        while stack:
            v, es = stack.pop()
            if es and (v not in best or len(es) < len(best[v])):
                best[v] = es
            if len(es) == self.t: continue
            for e in self.inc[v]:
                self.calls += 1
                if self.rho[e] >= self.nreal: continue
                stack.append((self.other(e, v), es + [e]))
        return best
    def decode(self, ybits):
        t = self.t
        odd = [v for v in range(self.nv) if (ybits >> v) & 1]
        if len(odd) > 2 * t or len(odd) % 2: return None
        P = {u: self.paths_from(u) for u in odd}
        k = len(odd)
        D = {0: (0, None)}
        for U in range(1, 1 << k):
            if bin(U).count("1") % 2: continue
            a = (U & -U).bit_length() - 1
            bestc, bestb = t + 1, None
            for b in range(a + 1, k):
                if (U >> b) & 1:
                    p = P[odd[a]].get(odd[b])
                    c = (len(p) if p is not None else t + 1) + D[U & ~(1 << a) & ~(1 << b)][0]
                    c = min(c, t + 1)
                    if c < bestc: bestc, bestb = c, b
            D[U] = (bestc, bestb)
        U = (1 << k) - 1
        if D[U][0] > t: return None
        mult = {}
        while U:
            a = (U & -U).bit_length() - 1
            b = D[U][1]
            for e in P[odd[a]][odd[b]]:
                mult[e] = mult.get(e, 0) ^ 1
            U &= ~(1 << a) & ~(1 << b)
        S = sorted(self.rho[e] for e, c in mult.items() if c)
        return S

def S3():
    nv, E = tutte_coxeter()
    ne = len(E); nreal = 32
    bm = boundary_masks(nv, E)
    tot = 0; heavy = 0; hv = 0; rej = 0
    for t in (1, 2, 3):
        for trial in range(6):
            rho = list(range(ne)); random.shuffle(rho)
            sigma = [None] * ne
            for e in range(ne): sigma[rho[e]] = e
            def L(S):
                b = 0
                for i in S: b ^= bm[sigma[i]]
                return b
            table = {}
            for w in range(t + 1):
                for S in itertools.combinations(range(nreal), w):
                    y = L(S)
                    assert y not in table       # uniqueness (a)
                    table[y] = list(S)
            dec = Dec(nv, E, rho, nreal, t)
            for y, S in table.items():
                assert dec.decode(y) == S
                tot += 1
            for _ in range(1500):
                w = random.randint(t + 1, 14)
                x = random.sample(range(nreal), w)
                y = L(x)
                got = dec.decode(y)
                heavy += 1
                if y in table:
                    assert got == table[y]; hv += 1
                else:
                    assert got is None; rej += 1
            # arbitrary (possibly non-syndrome) y
            for _ in range(500):
                y = random.getrandbits(nv)
                got = dec.decode(y)
                assert got == table.get(y)
    print("S3 decoder on Tutte-Coxeter (45 edges, 32 real, 13 padded), t = 1, 2, 3, 6 permutations each: %d supports of size <= t recovered; %d heavier inputs: %d collide with a light set (decoder returns that set), %d rejected; 9000 arbitrary 30-bit vectors agree with the table" % (tot, heavy, hv, rej))

def compaction(bits, t):
    """Tree of Section 3 (b): returns (capped count, list of first min(2t, size) occupied indices)."""
    m = len(bits)
    size = 1
    while size < m: size *= 2
    bits = bits + [0] * (size - m)
    nodes = [((1 if b else 0), ([0] if b else [])) for b in bits]
    width = 1
    cap = 2 * t + 1
    while len(nodes) > 1:
        nxt = []
        for i in range(0, len(nodes), 2):
            (cl, ll), (cr, lr) = nodes[i], nodes[i + 1]
            Lmax = min(2 * t, 2 * width)
            # shift the right list by the capped left count, add child size, truncate
            merged = ll + [width + j for j in lr]
            merged = merged[:Lmax]
            nxt.append((min(cap, cl + cr), merged))
        nodes = nxt; width *= 2
    return nodes[0]

def S4():
    for _ in range(3000):
        m = random.randint(1, 70); t = random.randint(1, 5)
        dens = random.choice([0.02, 0.1, 0.5, 0.9])
        bits = [1 if random.random() < dens else 0 for _ in range(m)]
        c, lst = compaction(bits, t)
        ones = [i for i, b in enumerate(bits) if b]
        assert c == min(2 * t + 1, len(ones))
        assert lst == ones[:2 * t]
    # cost recurrence: nodes at level j (children of size 2^(j-1)) cost L*log2(L+1)*(j+1) + L*(j+1) + log2(t+2)
    out = []
    for t in (1, 2, 4, 16, 64, 256, 4096):
        m = 1 << 30
        tot = 0.0
        for j in range(1, 31):
            Lm = min(2 * t, 2 ** j)
            tot += (m / 2 ** j) * (Lm * math.log2(Lm + 1) * (j + 1) + Lm * (j + 1) + math.log2(t + 2))
        out.append("%d:%.2f" % (t, tot / (m * math.log2(t + 2) ** 3)))
    print("S4 compaction tree agrees with the direct list on 3000 random inputs (overweight included); cost / (m log^3(t+2)) for m = 2^30 and t = " + ", ".join(out))

def S5():
    n_checked = 0; worst = 0.0
    for n in (20, 37, 64):
        for b in range(2, n // 2):
            for t in range(1, min(b, 6)):
                for w in range(t + 1, n + 1):
                    # exact P[at most t of the b sampled coordinates are ones]
                    p = Fraction(sum(math.comb(w, j) * math.comb(n - w, b - j) for j in range(0, t + 1)), math.comb(n, b))
                    bound = math.comb(b, t) * Fraction(n - w, n) ** (b - t)
                    assert p <= bound, (n, b, t, w)
                    n_checked += 1
    print("S5 guard: exact hypergeometric tail <= binom(b,t)(1-w/n)^(b-t) on %d parameter sets (n = 20, 37, 64)" % n_checked)

def S6():
    # L = [|x| = 1 or |x| = n] with centers 0 and 1^n, t = 1, real coordinates = all 45 edges of Tutte-Coxeter
    nv, E = tutte_coxeter(); n = len(E)
    bm = boundary_masks(nv, E)
    fa = 0; tests = 0
    for trial in range(5):
        rho = list(range(n)); random.shuffle(rho)
        sigma = [None] * n
        for e in range(n): sigma[rho[e]] = e
        dec = Dec(nv, E, rho, n, 1)
        def L(S):
            b = 0
            for i in S: b ^= bm[sigma[i]]
            return b
        Lall = L(range(n))
        def accept(x):
            y = L(x)
            s0 = dec.decode(y); s1 = dec.decode(y ^ Lall)
            return (s0 is not None and len(s0) == 1) or (s1 is not None and len(s1) == 0)
        for i in range(n): assert accept([i])
        assert accept(list(range(n)))
        assert not accept([])
        for i in range(n): assert not accept([j for j in range(n) if j != i])
        for _ in range(3000):
            w = random.randint(2, n - 2)
            x = random.sample(range(n), w)
            tests += 1
            if accept(x):
                fa += 1
                y = L(x)
                # a false accept must be a genuine collision with a positive
                assert bin(y).count("1") == 2 or y == Lall
    print("S6 two centers 0 and 1^n, t = 1, without the weight guard: positives always accepted, weights 0 and n-1 always rejected; %d of %d random negatives accepted, each a syndrome collision with a positive (these are what (2) and the guard bound)" % (fa, tests))

S1S2(); S3(); S4(); S5(); S6()
print("ALL TESTS PASSED")
