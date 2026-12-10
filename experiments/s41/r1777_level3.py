"""Round 1777 (R817): d = 7 family with a candidate level-3 node u (B(w, u) = w, B(u, C) = 0, B(u, s) = 0, im M_u in span(u, w)); tests whether u is a genuine level-3 node (Z3 nonempty) and whether the tree rule closes at depth 3; also records ones of level-2 rows inside span(w, s2, c2) for a second selected pendant s2 (open case of R816).
Old header: Round 1776 (R816): rows of level-2 nodes. Same linear family as r1775_level2cex.py but WITHOUT the condition w + s in R_2, so w is a genuine level-2 node. For every level-2 node u in T2 the program classifies the points v != u with row_u(v) = 1 and checks the exact formula (1_C + 1_S + 1_T2) N = 1_Z3, Z3 = points with B(v, C) = 0 and B(v, S) = 0 hit an odd number of times by T2.
Old header: Round 1775 (R815): search for d = 6 forms in which a level-2 candidate w of a 3-cycle is NOT selected (w + s in R_2), testing C1527 (i).
Basis e0 = x, e1 = y, e2 = z, e3 = s, e4 = w, e5 = t. Linear constraints on the 90 coefficients of B(e_i, e_j) (i < j):
 3-cycle arcs B(x,y) = x, B(y,z) = y, B(z,x) = z; im M_x in span(x,z), im M_y in span(x,y), im M_z in span(y,z);
 pendant s at x: B(x,s) = x, im M_s in span(s,x); level-2 node w: B(s,w) = s, B(w,x) = B(w,y) = B(w,z) = 0, im M_w in span(w,s);
 w + s in R_2: im M_(w+s) in span(x, w + s) (it contains x = M_(w+s) x and w + s = M_(w+s) w).
The affine solution space is sampled; each sample is analysed directly: R_2, arcs, whether C is a 3-cycle, s a selected pendant (s + x not in R_2),
w a level-2 node, and the left kernel of N against the pendant-tree vector of R791 and the depth-2 vector 1_C + 1_S + 1_Z_odd.
Usage: python3 r1775_level2cex.py samples seed"""
import sys
import random

samples, seed = int(sys.argv[1]), int(sys.argv[2])
rng = random.Random(seed)
D = 7
pairs = [(a, b) for a in range(D) for b in range(a + 1, D)]
pidx = {p: t for t, p in enumerate(pairs)}
NV = len(pairs) * D


def var(a, b, k):
    if a > b:
        a, b = b, a
    return pidx[(a, b)] * D + k


def Bexpr(u, w):
    out = []
    for k in range(D):
        mask = 0; const = 0
        for a in range(D):
            if (u >> a) & 1:
                for b in range(D):
                    if (w >> b) & 1:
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

# solve: reduced row echelon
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
# full reduction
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


stats = dict(uLevel3=0, tree3ok=0, z3eqT3=0, openCase=0, lev2=0, formula=0, closed=0, bad_CSP=0, in_w_spanC=0, annihilated=0, other=0, tot=0, valid=0, cex=0, treeok=0, depth2ok=0, wInZ=0, wInL2=0, hits2=0, otherIsWS=0)
for it in range(samples if samples else (1 << len(free))):
    val = sample(); stats["tot"] += 1
    M = {u: rows_of(val, u) for u in range(1 << D)}
    R = [u for u in range(1 << D) if rank(M[u]) <= 2]
    Rs = set(R)
    if not all(q in Rs for q in (x, y, z, s, w, uu)):
        continue
    # selection of s: s + x not in R_2
    if (s ^ x) in Rs:
        continue
    arc = lambda a, b: a != b and apply(M[a], b) == a
    C = [x, y, z]
    if sum(arc(c, s) for c in C) != 1 or any(arc(s, c) for c in C):
        continue
    stats["valid"] += 1
    # w: level-2 candidate (arcs from S only from s, no arcs to or from C) and not selected since w + s in R_2
    if any(arc(c, w) or arc(w, c) for c in C):
        continue
    stats["cex"] += 1
    n = len(R); idx = {u: i for i, u in enumerate(R)}
    Nr = []
    for u in R:
        v = 0
        for j, q in enumerate(R):
            if apply(M[u], q) == u:
                v |= 1 << j
        Nr.append(v)

    def inleft(vec):
        acc = 0
        for u in vec:
            acc ^= Nr[idx[u]]
        return acc == 0
    # pendants of C, selected pendants S, Z_odd
    P = [u for u in R if u not in C and sum(arc(c, u) for c in C) == 1]
    S = [u for u in P if (u ^ [c for c in C if arc(c, u)][0]) not in Rs]
    Z = [u for u in R if u not in C and u not in P and all(apply(M[u], c) == 0 for c in C) and sum(arc(q, u) for q in S) % 2 == 1]
    # tree rule level 2: candidates with one arc from S, none to C or S; selected iff u + parent not in R_2
    L2 = [u for u in R if u not in C and u not in S and not any(arc(c, u) or arc(u, c) for c in C) and not any(arc(u, q) for q in S) and sum(arc(q, u) for q in S) == 1]
    T2 = [u for u in L2 if (u ^ [q for q in S if arc(q, u)][0]) not in Rs]
    hitters = [q for q in S if arc(q, w)]
    stats["wInZ"] += (w in Z); stats["wInL2"] += (w in L2); stats["hits2"] += (len(hitters) == 2)
    stats["otherIsWS"] += any(q == (w ^ s) for q in hitters)
    if w not in T2:
        continue
    stats["lev2"] += 1
    acc = 0
    for u in C + S + T2:
        acc ^= Nr[idx[u]]
    e3 = [R[j] for j in range(n) if (acc >> j) & 1]
    Z3 = [v for v in R if v not in C and v not in S and v not in T2 and all(apply(M[v], c) == 0 for c in C) and all(apply(M[v], q) == 0 for q in S) and sum(arc(u2, v) for u2 in T2) % 2 == 1]
    stats["formula"] += (sorted(e3) == sorted(Z3)); stats["closed"] += (len(e3) == 0)
    if uu in Z3:
        stats["uLevel3"] += 1
        L3 = [v for v in R if v not in C and v not in S and v not in T2 and not any(arc(c, v) or arc(v, c) for c in C) and not any(arc(v, q) for q in S + T2) and sum(arc(q, v) for q in T2) == 1]
        T3 = [v for v in L3 if (v ^ [q for q in T2 if arc(q, v)][0]) not in Rs]
        stats["tree3ok"] += inleft(C + S + T2 + T3)
        stats["z3eqT3"] += (sorted(Z3) == sorted(T3))
    # open case of R816: ones of level-2 rows inside span(w2, s2, c2) for selected s2 other than the parent
    for u2 in T2:
        par = [q for q in S if arc(q, u2)][0]
        for s2 in S:
            if s2 == par:
                continue
            c2 = [c for c in C if arc(c, s2)][0]
            spn = {u2 ^ a ^ b for a in (0, s2) for b in (0, c2)} | {a ^ b for a in (0, s2) for b in (0, c2)}
            for v in R:
                if v != u2 and v in spn and arc(u2, v):
                    stats["openCase"] += 1
    for u2 in T2:
        par = [q for q in S if arc(q, u2)][0]
        for v in R:
            if v == u2 or not arc(u2, v):
                continue
            if v in C or v in S or v in P:
                stats["bad_CSP"] += 1
            elif any((v ^ u2 ^ t) == 0 for t in (0, x, y, z, x ^ y, x ^ z, y ^ z, x ^ y ^ z)):
                stats["in_w_spanC"] += 1
            elif all(apply(M[v], c) == 0 for c in C) and all(apply(M[v], q) == 0 for q in S):
                stats["annihilated"] += 1
            else:
                stats["other"] += 1
    stats["treeok"] += inleft(C + S + T2)
    stats["depth2ok"] += inleft(C + S + Z)
    if stats["cex"] <= 3:
        print("  counterexample candidate: n=%d, S=%d, Z_odd=%d (contains w: %s), L2=%d, T2=%d; tree vector in left kernel %s; 1_C+1_S+1_Z in left kernel %s"
              % (n, len(S), len(Z), w in Z, len(L2), len(T2), inleft(C + S + T2), inleft(C + S + Z)))
print(stats)
