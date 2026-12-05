#!/usr/bin/env python3
"""Audit run 47: tests for LB45, LB46, LB47 (two code rows, pure dimension p and p + 1).
Standard library only.  Usage:
  python3 audit_lb45_lb46_lb47.py blockq     # LB45: T1 mod A for ALL 7^p sums of block lines (p = 3, 5; p = 7 with 'blockq7')
  python3 audit_lb45_lb46_lb47.py pairs      # LB46: common coordinate transversals, ordered pairs meeting in one coordinate
  python3 audit_lb45_lb46_lb47.py pencil     # LB47, second half: pencils C, D with C D = 0
  python3 audit_lb45_lb46_lb47.py system     # LB46 + LB47 first half: the linear system T_r = sum l_ri F_i + u G_r, p = 5
Conventions: F2; exterior algebra = squarefree commutative algebra; moving variables y_b = b, z_b = p + b,
w_b = 2p + b; row a has the triples (y_b, z_{a+b}, w_{a+lam b}).
"""
import sys, random, itertools

def row(p, lam, a):
    return [(b, p + (a + b) % p, 2 * p + (a + lam * b) % p) for b in range(p)]

# ---------------- LB45: block quotient ----------------
def blockq(p, lam, r0, r1, verbose=True):
    R0 = row(p, lam, r0); R1 = row(p, lam, r1)
    blk = {}
    for i, t in enumerate(R0):
        for k, c in enumerate(t): blk[c] = (i, k)
    # for each line m (3-bit mask on the block), images of the 3 block coordinates in F2^2 (bits 0, 1)
    IMG = {}
    for m in range(1, 8):
        piv = [k for k in range(3) if m >> k & 1][0]
        others = [k for k in range(3) if k != piv]
        img = [0, 0, 0]
        img[others[0]] = 1; img[others[1]] = 2
        img[piv] = (1 if m >> others[0] & 1 else 0) | (2 if m >> others[1] & 1 else 0)
        IMG[m] = img
        # sanity: the line generator maps to zero
        s = 0
        for k in range(3):
            if m >> k & 1: s ^= img[k]
        assert s == 0
    zeros = 0; zero_coord_transv = 0; coord_transv = 0
    for choice in itertools.product(range(1, 8), repeat=p):
        T = set()
        for t in R1:
            vecs = []
            for c in t:
                i, k = blk[c]
                v = IMG[choice[i]][k]
                vecs.append([2 * i + e for e in range(2) if v >> e & 1])
            for mono in itertools.product(*vecs):
                if len(set(mono)) == 3:
                    T ^= {frozenset(mono)}
        coord = all(m in (1, 2, 4) for m in choice)
        ct = False
        if coord:
            sel = {R0[i][(1, 2, 4).index(choice[i])] for i in range(p)}
            ct = all(len(sel & set(t)) == 1 for t in R1)
            coord_transv += ct
        if not T:
            zeros += 1
            zero_coord_transv += ct
        else:
            assert not ct
    if verbose:
        print(f"blockq p={p} lam={lam} rows ({r0},{r1}): covers {7**p}; T1 = 0 mod A: {zeros}; "
              f"of these coordinate common transversals: {zero_coord_transv}; "
              f"coordinate common transversals in all: {coord_transv}")
    return zeros, zero_coord_transv, coord_transv

# ---------------- LB46: pairs of common transversals ----------------
def transversals(p, lam, r0=0, r1=1):
    R0 = row(p, lam, r0); R1 = row(p, lam, r1)
    out = []
    for ch in itertools.product(range(3), repeat=p):
        sel = frozenset(R0[i][ch[i]] for i in range(p))
        if all(len(sel & set(t)) == 1 for t in R1): out.append(sel)
    return out

def pairs():
    for p, lam in ((5, 2), (5, 3), (7, 2), (7, 3), (7, 5), (11, 2), (11, 3)):
        tr = transversals(p, lam)
        cnt = {}
        for A in tr:
            for B in tr:
                k = len(A & B); cnt[k] = cnt.get(k, 0) + 1
        print(f"pairs p={p} lam={lam}: common coordinate transversals {len(tr)}; ordered pairs by size of the intersection {dict(sorted(cnt.items()))}")

# ---------------- LB47: pencils ----------------
def bmul(A, B):
    out = set()
    for a in A:
        for b in B:
            if not (a & b): out ^= {a | b}
    return out

def rank_biv(C, n):
    rows = [0] * n
    for m in C:
        i, j = [k for k in range(n) if m >> k & 1]
        rows[i] ^= 1 << j; rows[j] ^= 1 << i
    r = 0; basis = {}
    for v in rows:
        while v:
            h = v.bit_length() - 1
            if h in basis: v ^= basis[h]
            else: basis[h] = v; r += 1; break
    return r

def support(C, n):
    """the span of the rows of the alternating matrix = image of the contraction map; returns set of vectors"""
    rows = [0] * n
    for m in C:
        i, j = [k for k in range(n) if m >> k & 1]
        rows[i] ^= 1 << j; rows[j] ^= 1 << i
    sp = {0}
    for v in rows:
        if v not in sp: sp |= {s ^ v for s in sp}
    return sp

def pencil():
    # (1) kernel of multiplication by a Darboux form of rank 2r
    for r in (1, 2, 3, 4):
        for extra in (0, 1, 2):
            n = 2 * r + extra
            if n > 9 or n < 4: continue
            C = {(1 << 2 * k) | (1 << 2 * k + 1) for k in range(r)}
            mons = [(1 << i) | (1 << j) for i in range(n) for j in range(i + 1, n)]
            quart = {}
            vecs = []
            for m in mons:
                v = 0
                for q in bmul(C, {m}):
                    v ^= 1 << quart.setdefault(q, len(quart))
                vecs.append(v)
            basis = {}; rk = 0
            for v in vecs:
                while v:
                    h = v.bit_length() - 1
                    if h in basis: v ^= basis[h]
                    else: basis[h] = v; rk += 1; break
            ker = len(mons) - rk
            exp = {1: None, 2: 5 if extra == 0 else 5}.get(r, 1)
            print(f"pencil: rank {2*r}, n={n}: dim of {{D: C D = 0}} = {ker}" + (f" (expected {exp})" if exp else ""))
            if exp: assert ker == exp
    # (2) all pencils in Lambda^2 F2^4 with C D = 0
    n = 4
    mons = [(1 << i) | (1 << j) for i in range(n) for j in range(i + 1, n)]
    els = []
    for mask in range(1, 64):
        els.append(frozenset(mons[k] for k in range(6) if mask >> k & 1))
    pencils = set()
    for C in els:
        for D in els:
            if D != C and not bmul(C, D):
                pencils.add(frozenset((C, D, frozenset(set(C) ^ set(D)))))
    types = {}
    mixed = set()
    for P in pencils:
        rk = tuple(sorted(rank_biv(C, n) for C in P))
        if rk == (2, 2, 2):
            common = set.intersection(*[support(C, n) for C in P]) - {0}
            key = ("ranks 2,2,2", "common divisor" if common else "NO common divisor")
        else:
            key = ("ranks", rk)
            mixed.add(P)
        types[key] = types.get(key, 0) + 1
    print("pencil: pencils in Lambda^2 F2^4 with zero product, by type:", types)
    assert set(types) == {("ranks 2,2,2", "common divisor"), ("ranks", (2, 4, 4))}
    # orbit of <ab, ac+bd> under GL4(F2)
    def act(g, C):
        out = set()
        for m in C:
            i, j = [k for k in range(n) if m >> k & 1]
            vi, vj = g[i], g[j]
            for a in range(n):
                if vi >> a & 1:
                    for b in range(n):
                        if vj >> b & 1 and a != b: out ^= {(1 << a) | (1 << b)}
        return frozenset(out)
    gens = []
    for i in range(n):
        for j in range(n):
            if i != j:
                g = [1 << k for k in range(n)]; g[i] ^= 1 << j; gens.append(g)
    P0 = frozenset((frozenset({3}), frozenset({5, 10}), frozenset({3, 5, 10})))   # ab, ac+bd, sum
    orbit = {P0}; todo = [P0]
    while todo:
        P = todo.pop()
        for g in gens:
            Q = frozenset(act(g, C) for C in P)
            if Q not in orbit: orbit.add(Q); todo.append(Q)
    print(f"pencil: pencils of ranks (2,4,4): {len(mixed)}; GL4-orbit of <ab, ac+bd>: {len(orbit)}; equal: {orbit == mixed}")
    assert orbit == mixed
    # (3) n = 6: C = x0 x1, all decomposable D with C D = 0 share a vector with C and C + D has rank <= 2
    n = 6
    vec = range(1, 64)
    seen = set(); bad = 0
    for a in vec:
        for b in vec:
            if b <= a: continue
            D = set()
            for i in range(n):
                for j in range(n):
                    if i != j and a >> i & 1 and b >> j & 1: D ^= {(1 << i) | (1 << j)}
            D = frozenset(D)
            if not D or D in seen: continue
            seen.add(D)
            if D == frozenset({3}): continue
            if not bmul({3}, D):
                common = (support({3}, n) & support(D, n)) - {0}
                if not common or rank_biv(set(D) ^ {3}, n) != 2: bad += 1
    print(f"pencil: n=6, C = x0 x1, decomposable D: {len(seen)}; with C D = 0 but no common vector: {bad}")
    assert bad == 0

# ---------------- LB46 + LB47 first half: linear system ----------------
class Sys2:
    def __init__(self, n):
        self.n = n
        self.pairs = list(itertools.combinations(range(n), 2))
        self.trip = {t: i for i, t in enumerate(itertools.combinations(range(n), 3))}
        self.NC = len(self.trip)
        self.mono = [[0] * len(self.pairs) for _ in range(n)]
        for c in range(n):
            for q, (u, v) in enumerate(self.pairs):
                if c != u and c != v:
                    self.mono[c][q] = 1 << self.trip[tuple(sorted((c, u, v)))]
    def cubic(self, triples):
        t = 0
        for tr in triples: t ^= 1 << self.trip[tuple(sorted(tr))]
        return t
    def lin_times(self, l):
        """list over pairs q of the cubic l * q (bitmask)"""
        cs = [c for c in range(self.n) if l >> c & 1]
        out = []
        for q in range(len(self.pairs)):
            v = 0
            for c in cs: v ^= self.mono[c][q]
            out.append(v)
        return out
    def solvable(self, l0, l1, u, T0, T1, two_rows=True):
        """is there F_i, G_0, G_1 with T_r = sum_i l_ri F_i + u G_r (r = 0, 1)?"""
        NC = self.NC
        basis = {}
        def reduce(v):
            while v:
                h = v.bit_length() - 1
                w = basis.get(h)
                if w is None: return v
                v ^= w
            return 0
        def add(v):
            v = reduce(v)
            if v: basis[v.bit_length() - 1] = v
        for i in range(len(l0)):
            A = self.lin_times(l0[i]); B = self.lin_times(l1[i])
            for q in range(len(self.pairs)): add(A[q] | (B[q] << NC))
        if u:
            U = self.lin_times(u)
            for q in range(len(self.pairs)):
                add(U[q]); add(U[q] << NC)
        return reduce(T0 | (T1 << NC)) == 0

def rand_gl(k, rng):
    while True:
        rows = [rng.randrange(1, 1 << k) for _ in range(k)]
        sp = {0}; ok = True
        for r in rows:
            if r in sp: ok = False; break
            sp |= {s ^ r for s in sp}
        if ok: return rows

def system():
    rng = random.Random(47)
    p = 5; n = 15; S = Sys2(n)
    for lam in (2, 3):
        R0 = row(p, lam, 0); R1 = row(p, lam, 1)
        T0 = S.cubic(R0); T1 = S.cubic(R1)
        # controls
        cov = [1 << t[0] for t in R0]
        assert S.solvable(cov[:4], cov[:4], cov[4], T0, T0)          # one row twice: solvable
        l0 = [rng.randrange(1, 1 << n) for _ in range(4)]; l1 = [rng.randrange(1, 1 << n) for _ in range(4)]
        u = rng.randrange(1, 1 << n)
        F = [rng.getrandbits(105) for _ in range(4)]; G = [rng.getrandbits(105), rng.getrandbits(105)]
        P0 = 0; P1 = 0
        for i in range(4):
            A = S.lin_times(l0[i]); B = S.lin_times(l1[i])
            for q in range(105):
                if F[i] >> q & 1: P0 ^= A[q]; P1 ^= B[q]
        U = S.lin_times(u)
        for q in range(105):
            if G[0] >> q & 1: P0 ^= U[q]
            if G[1] >> q & 1: P1 ^= U[q]
        assert S.solvable(l0, l1, u, P0, P1)                           # planted: solvable
        assert not S.solvable(l0, l1, u, P0 ^ 1, P1)                   # perturbed: not solvable (generic)
        print(f"system p=5 lam={lam}: controls pass (one row twice solvable; planted solvable; perturbed not)")
        # (i) the configurations left by LB46: common coordinate transversals meeting in one coordinate
        tr = transversals(p, lam)
        cfg = [(A, B) for A in tr for B in tr if len(A & B) == 1]
        perms = list(itertools.permutations(range(4)))
        tot = 0; sol = 0
        for (A, B) in cfg:
            (uc,) = tuple(A & B)
            a = sorted(A - {uc}); b = sorted(B - {uc})
            Ms = [[1 << s for s in pm] for pm in perms] + [rand_gl(4, rng) for _ in range(6)]
            for M in Ms:
                l0 = [1 << c for c in a]
                l1 = []
                for rw in M:
                    v = 0
                    for j in range(4):
                        if rw >> j & 1: v |= 1 << b[j]
                    l1.append(v)
                tot += 1
                sol += S.solvable(l0, l1, 1 << uc, T0, T1)
        print(f"system p=5 lam={lam}: LB46 configurations {len(cfg)} (ordered pairs), all 24 matchings + 6 random bases each: systems {tot}, solvable {sol}")
        # (ii) arbitrary sums of block lines through a common u
        def cover_through(R, uvec):
            lines = []
            for t in R:
                comp = 0
                for c in t:
                    if uvec >> c & 1: comp |= 1 << c
                if comp: lines.append(comp)
                else:
                    m = rng.randrange(1, 8)
                    lines.append(sum(1 << t[k] for k in range(3) if m >> k & 1))
            return lines
        def complement_basis(lines, uvec):
            # random basis of a complement of u in span(lines): random combos, checked
            while True:
                vs = []
                for _ in range(len(lines) - 1):
                    v = 0
                    for l in lines:
                        if rng.random() < 0.5: v ^= l
                    vs.append(v)
                sp = {0, uvec}; ok = True
                for v in vs:
                    if v in sp: ok = False; break
                    sp |= {s ^ v for s in sp}
                if ok: return vs
        tot = 0; sol = 0
        for it in range(150):
            kind = it % 3
            if kind == 0: uvec = 1 << rng.randrange(n)
            elif kind == 1:
                t = rng.choice(R0); uvec = (1 << t[0]) | (1 << t[1])
            else:
                # u in one row-0 block and spread over row-1 blocks, or generic
                t = rng.choice(R0); uvec = sum(1 << c for c in t)
            L0 = cover_through(R0, uvec); L1 = cover_through(R1, uvec)
            tot += 1
            sol += S.solvable(complement_basis(L0, uvec), complement_basis(L1, uvec), uvec, T0, T1)
        print(f"system p=5 lam={lam}: random block-line covers through a common u (u a coordinate, a sum of 2 or of 3 coordinates of one row-0 triple): systems {tot}, solvable {sol}")

if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "blockq":
        for (r0, r1) in ((0, 1), (0, 2), (1, 2), (1, 0)): blockq(3, 2, r0, r1)
        for lam in (2, 3, 4): blockq(5, lam, 0, 1)
        blockq(5, 3, 0, 2); blockq(5, 3, 1, 0)
    elif mode == "blockq7": blockq(7, 3, 0, 1)
    elif mode == "pairs": pairs()
    elif mode == "pencil": pencil()
    elif mode == "system": system()
