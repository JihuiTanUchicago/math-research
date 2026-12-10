"""Round 1778 (R818): checks of the uniform induction for the pendant tree of a 3-cycle (C1533) on the d = 7 linear family of r1777_level3.py
(basis x, y, z, s, w, t, uu: 3-cycle, selected pendant s at x, level-2 node w, candidate level-3 node uu).
For every member the tree is built level by level with the uniform rule:
  T0 = C; T1 = S (selected pendants); for k >= 2, L(k) = points of R_2 outside the structure with no arc to or from C,
  no arc to T1..T(k-1), no arc from T1..T(k-2), and exactly one arc from T(k-1) (the parent); T(k) = members of L(k) whose sum with the parent is outside R_2;
  Z(k) = points of R_2 outside the structure annihilated by C, T1, ..., T(k-2) and hit an odd number of times by T(k-1).
Recorded per level k >= 2 and per node w in T(k) with parent p, grandparent g, great-grandparent gg (gg = cycle predecessor of g when k = 2):
  hypIm: im M_p = span(p, g); hypPG: B(p, g) = g; hypPE: B(p, q) = 0 for q in C and T1..T(k-3) and for level k-2 nodes other than g;
  rank3: M_(w+p+g) gg = gg, M_(w+p+g) p = g, M_(w+p+g) w = w + p and these three are independent (so w + p + g is outside R_2);
  wpZ: if w + p lies in R_2 then w + p lies in Z(k-1) (never triggered when w is selected; counted over the candidates L(k));
  rowSpan: row_w vanishes on span(E), E = C + T1 + ... + T(k-1); rowCoset: on w + span(E) its only one is w;
  rowAnn: every other one of row_w is annihilated by every node of E; rowTT: row_w has no one on T(k) other than w;
  ZeqT: Z(k) = T(k) = L(k); formula: (1_C + 1_T1 + ... + 1_T(k)) N = 1_Z(k+1); indep: the nodes of C + T1 + ... + T(k) are linearly independent;
  SC: R_2 meets span(C + T1 + ... + T(k)) only in that node set together with the pendants of C.
Usage: python3 r1778_induct.py samples seed   (samples = 0 enumerates the whole family)"""
import sys
import random

samples, seed = int(sys.argv[1]), int(sys.argv[2])
rng = random.Random(seed)
D = 7
pairs = [(a, b) for a in range(D) for b in range(a + 1, D)]
pidx = {pq: t for t, pq in enumerate(pairs)}
NV = len(pairs) * D


def var(a, b, k):
    if a > b:
        a, b = b, a
    return pidx[(a, b)] * D + k


def Bexpr(u, v):
    out = []
    for k in range(D):
        mask = 0; const = 0
        for a in range(D):
            if (u >> a) & 1:
                for b in range(D):
                    if (v >> b) & 1:
                        if a == b:
                            if k == a:
                                const ^= 1
                        else:
                            mask ^= 1 << var(a, b, k)
        out.append((mask, const))
    return out


x, y, z, s, w, t, uu = 1, 2, 4, 8, 16, 32, 64
rows = []


def eq(u, v, target):
    for k, (mask, const) in enumerate(Bexpr(u, v)):
        rows.append((mask, const ^ ((target >> k) & 1)))


def image_in(u, span_vecs):
    ann = [f for f in range(1, 1 << D) if all(bin(f & g).count("1") % 2 == 0 for g in span_vecs)]
    basis = []; pv = {}
    for f in ann:
        g = f
        while g:
            h = g.bit_length() - 1
            if h in pv:
                g ^= pv[h]
            else:
                pv[h] = g; basis.append(f); break
    for j in range(D):
        ex = Bexpr(u, 1 << j)
        for f in basis:
            mask = 0; const = 0
            for k in range(D):
                if (f >> k) & 1:
                    mask ^= ex[k][0]; const ^= ex[k][1]
            rows.append((mask, const))


eq(x, y, x); eq(y, z, y); eq(z, x, z)
image_in(x, [x, z]); image_in(y, [x, y]); image_in(z, [y, z])
eq(x, s, x); image_in(s, [s, x])
eq(s, w, s); eq(w, x, 0); eq(w, y, 0); eq(w, z, 0); image_in(w, [w, s])
eq(w, uu, w); eq(uu, x, 0); eq(uu, y, 0); eq(uu, z, 0); eq(uu, s, 0); image_in(uu, [uu, w])

piv = {}
for mask, rhs in rows:
    while mask:
        h = mask.bit_length() - 1
        if h in piv:
            pm, pr = piv[h]; mask ^= pm; rhs ^= pr
        else:
            piv[h] = (mask, rhs); break
    if mask == 0 and rhs:
        print("system inconsistent"); sys.exit(0)
keys = sorted(piv)
for h in keys:
    pm, pr = piv[h]
    for h2 in keys:
        if h2 != h:
            m2, r2 = piv[h2]
            if (m2 >> h) & 1:
                piv[h2] = (m2 ^ pm, r2 ^ pr)
free = [v for v in range(NV) if v not in piv]
print("unknowns %d, rank %d, free %d" % (NV, len(piv), len(free)))
ENUM = [0]


def sample():
    val = 0
    if samples == 0:
        e = ENUM[0]; ENUM[0] += 1
        for i, v in enumerate(free):
            if (e >> i) & 1:
                val |= 1 << v
    else:
        for v in free:
            if rng.random() < 0.5:
                val |= 1 << v
    for h, (pm, pr) in piv.items():
        bit = pr ^ (bin(pm & val & ~(1 << h)).count("1") & 1)
        if bit:
            val |= 1 << h
    return val


def rows_of(val, u):
    r = [((u >> k) & 1) << k for k in range(D)]
    for (a, b), tix in pidx.items():
        for k in range(D):
            if (val >> (tix * D + k)) & 1:
                if (u >> a) & 1:
                    r[k] ^= 1 << b
                if (u >> b) & 1:
                    r[k] ^= 1 << a
    return r


def apply(r, v):
    o = 0
    for k in range(D):
        if bin(r[k] & v).count("1") & 1:
            o |= 1 << k
    return o


def rank(vs):
    pv = {}; rk = 0
    for v in vs:
        while v:
            h = v.bit_length() - 1
            if h in pv:
                v ^= pv[h]
            else:
                pv[h] = v; rk += 1; break
    return rk


def span(vs):
    out = {0}
    for v in vs:
        out = out | {a ^ v for a in out}
    return out


keysS = ["members", "depth2", "depth3", "depth4", "hypIm", "hypPG", "hypPE", "rank3", "wpR2", "wpZ", "rowSpan", "rowCoset", "rowAnn", "rowTT",
         "ZeqT", "formula", "indep", "SC", "nodes", "levels"]
stats = {kk: 0 for kk in keysS}
bad = {kk: 0 for kk in keysS}
for it in range(samples if samples else (1 << len(free))):
    val = sample()
    M = {u: rows_of(val, u) for u in range(1 << D)}
    R = [u for u in range(1 << D) if rank(M[u]) <= 2]
    Rs = set(R)
    if not all(q in Rs for q in (x, y, z, s, w, uu)) or (s ^ x) in Rs:
        continue
    B = lambda a, b: apply(M[a], b)
    arc = lambda a, b: a != b and B(a, b) == a
    C = [x, y, z]
    if sum(arc(c, s) for c in C) != 1 or any(arc(s, c) for c in C) or any(arc(c, w) or arc(w, c) for c in C):
        continue
    stats["members"] += 1
    idx = {u: i for i, u in enumerate(R)}
    Nr = []
    for u in R:
        v = 0
        for j, q in enumerate(R):
            if B(u, q) == u:
                v |= 1 << j
        Nr.append(v)
    pred = {x: z, y: x, z: y}  # cycle predecessor: arc pred(c) -> c
    P = [u for u in R if u not in C and sum(arc(c, u) for c in C) == 1]
    parent = {}
    for u in P:
        parent[u] = [c for c in C if arc(c, u)][0]
    for c in C:
        parent[c] = pred[c]
    S = [u for u in P if (u ^ parent[u]) not in Rs]
    T = [C, S]
    k = 2
    while True:
        E = [q for lev in T for q in lev]
        Es = set(E)
        earlier = [q for lev in T[:-1] for q in lev]
        prev = T[-1]
        Lk = [v for v in R if v not in Es and v not in P and not any(arc(c, v) or arc(v, c) for c in C) and not any(arc(v, q) for q in E)
              and not any(arc(q, v) for q in earlier) and sum(arc(q, v) for q in prev) == 1]
        for v in Lk:
            parent[v] = [q for q in prev if arc(q, v)][0]
        Tk = [v for v in Lk if (v ^ parent[v]) not in Rs]
        old = [q for lev in T[:-2] for q in lev]  # C, T1, ..., T(k-2)
        Zk = [v for v in R if v not in Es and v not in P and all(B(v, q) == 0 for q in old) and sum(arc(q, v) for q in prev) % 2 == 1]
        if not Zk and not Tk:
            break
        stats["levels"] += 1
        stats["ZeqT"] += 1; bad["ZeqT"] += not (sorted(Zk) == sorted(Tk) == sorted(Lk))
        spE = span(E)
        for wn in Lk:
            p = parent[wn]
            if (wn ^ p) in Rs:
                stats["wpR2"] += 1
                # w + p must be a level k-1 point of Z(k-1): annihilated by C..T(k-3), hit oddly by T(k-2)
                old2 = [q for lev in T[:-3] for q in lev] if k >= 3 else []
                ok = all(B(wn ^ p, q) == 0 for q in old2) and (sum(arc(q, wn ^ p) for q in T[-2]) % 2 == 1)
                stats["wpZ"] += 1; bad["wpZ"] += not ok
        for wn in Tk:
            stats["nodes"] += 1
            p = parent[wn]; g = parent[p]; gg = parent[g]
            stats["hypIm"] += 1; bad["hypIm"] += not (all(apply(M[p], 1 << j) in span([p, g]) for j in range(D)))
            stats["hypPG"] += 1; bad["hypPG"] += not (B(p, g) == g)
            others = [q for lev in T[:-2] for q in lev if q != g]  # C, T1..T(k-2) except g
            stats["hypPE"] += 1; bad["hypPE"] += not all(B(p, q) == 0 for q in others)
            v3 = wn ^ p ^ g
            r3 = B(v3, gg) == gg and B(v3, p) == g and B(v3, wn) == (wn ^ p) and rank([gg, g, wn ^ p]) == 3
            stats["rank3"] += 1; bad["rank3"] += not r3
            ones = [v for v in R if v != wn and B(wn, v) == wn]
            stats["rowSpan"] += 1; bad["rowSpan"] += any(v in spE for v in ones)
            stats["rowCoset"] += 1; bad["rowCoset"] += any((v ^ wn) in spE for v in ones)
            stats["rowAnn"] += 1; bad["rowAnn"] += not all(B(v, q) == 0 for v in ones for q in E)
            stats["rowTT"] += 1; bad["rowTT"] += any(v in Tk for v in ones)
        T.append(Tk)
        E2 = [q for lev in T for q in lev]
        E2s = set(E2)
        acc = 0
        for u in E2:
            acc ^= Nr[idx[u]]
        lhs = sorted(R[j] for j in range(len(R)) if (acc >> j) & 1)
        oldn = [q for lev in T[:-1] for q in lev]
        Znext = sorted(v for v in R if v not in E2s and v not in P and all(B(v, q) == 0 for q in oldn) and sum(arc(q, v) for q in Tk) % 2 == 1)
        stats["formula"] += 1; bad["formula"] += not (lhs == Znext)
        stats["indep"] += 1; bad["indep"] += not (rank(E2) == len(E2))
        sp2 = span(E2)
        extra = [v for v in R if v in sp2 and v != 0 and v not in E2s and v not in P]
        stats["SC"] += 1; bad["SC"] += bool(extra)
        for v in extra:
            # classify the extra point: R_2 point of span(structure) that is neither a node nor a pendant
            hitT = sum(arc(q, v) for q in E2)
            annC = all(B(v, c) == 0 for c in C)
            key = "extra_k%d_hit%d_annC%d_N%d" % (k, hitT, annC, (sum(1 for u in E2 if arc(u, v)) % 2))
            stats[key] = stats.get(key, 0) + 1
            if v in sp2 and all(B(v, q) == 0 for q in E2):
                stats["extra_annAll"] = stats.get("extra_annAll", 0) + 1
        k += 1
        if k > 6:
            break
    depth = len(T) - 1
    if depth >= 2:
        stats["depth2"] += 1
    if depth >= 3:
        stats["depth3"] += 1
    if depth >= 4:
        stats["depth4"] += 1
print("checked:", stats)
print("failures:", bad)
