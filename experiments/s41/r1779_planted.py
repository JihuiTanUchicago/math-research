"""Round 1779 (R819): planted-tree linear families at d = 7 and d = 8 for the hypotheses (I_k), (N_k) of R818.
Random lifts of small forms almost never carry trees of depth >= 2, so trees are planted: basis e0, e1, e2 form a 3-cycle x -> y -> z -> x
(B(x, y) = x, B(y, z) = y, B(z, x) = z, im M_x in span(x, z), im M_y in span(x, y), im M_z in span(y, z)); a random shape assigns each further basis vector
either as a tree node with a random parent among the earlier planted nodes (parent a cycle node: a pendant; otherwise one level deeper) or leaves it free.
A planted node v with parent p at level j gets: B(p, v) = p, im M_v in span(v, p), B(v, q) = 0 for every planted node q of level < j - 1... precisely
for every planted node q other than p of level at most j - 1 (C counts as level 0) when j >= 2, and for the two other cycle nodes when j = 1.
The affine solution space is sampled; in every member EVERY directed 3-cycle (planted or not) is analysed with the uniform rule (as in r1779_tree.c):
(I_k), (N_k), Z(k) = L(k) = T(k), F(k), the tree vector in the left kernel; failures are reported with the level and, for (I) or (N) failures, whether F(k) holds.
Usage: python3 r1779_planted.py D shapes members seed [twin or triple]
Mode triple (D >= 6, round 1780): w1 = e4, w2 = e5 children of the pendant s = e3, and w3 = w1 + w2 + s planted as a third child of s.
Mode twin (D >= 6): basis e3 = p, e4 = p0 sibling pendants at x, e5 = w child of p, and the twin w0 = w + p + p0 planted as a child of p0;
tests whether (I_2) can fail through the relation w + w0 = p + p0."""
import sys
import random

D, shapes, members, seed = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
rng = random.Random(seed)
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


def solve_shape(par, level, twin=False, triple=False):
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

    x, y, z = 1, 2, 4
    eq(x, y, x); eq(y, z, y); eq(z, x, z)
    image_in(x, [x, z]); image_in(y, [x, y]); image_in(z, [y, z])
    for v in sorted(par):
        p = par[v]; j = level[v]; vv = 1 << v; pp = 1 << p
        eq(pp, vv, pp); image_in(vv, [vv, pp])
        if j == 1:
            for c in range(3):
                if c != p:
                    eq(vv, 1 << c, 0)
        else:
            for q in list(range(3)) + sorted(par):
                if q != p and q != v and level[q] <= j - 1:
                    eq(vv, 1 << q, 0)
    if twin:
        # twin node w0 = w + p + p0 (w child of p, p and p0 sibling pendants at x): child of p0, annihilated by C and p
        pp, p0, ww = 1 << 3, 1 << 4, 1 << 5
        w0 = ww ^ pp ^ p0
        eq(p0, w0, p0); image_in(w0, [w0, p0]); eq(w0, pp, 0)
        for c in range(3):
            eq(w0, 1 << c, 0)
    if triple:
        # dependent triple: w1 = e4, w2 = e5 children of s = e3, w3 = w1 + w2 + s planted as a further child of s
        ss, w1, w2 = 1 << 3, 1 << 4, 1 << 5
        w3 = w1 ^ w2 ^ ss
        eq(ss, w3, ss); image_in(w3, [w3, ss])
        for c in range(3):
            eq(w3, 1 << c, 0)
    piv = {}
    for mask, rhs in rows:
        while mask:
            h = mask.bit_length() - 1
            if h in piv:
                pm, pr = piv[h]; mask ^= pm; rhs ^= pr
            else:
                piv[h] = (mask, rhs); break
        if mask == 0 and rhs:
            return None
    keys = sorted(piv)
    for h in keys:
        pm, pr = piv[h]
        for h2 in keys:
            if h2 != h:
                m2, r2 = piv[h2]
                if (m2 >> h) & 1:
                    piv[h2] = (m2 ^ pm, r2 ^ pr)
    free = [v for v in range(NV) if v not in piv]
    return piv, free


def sample(piv, free):
    val = 0
    for v in free:
        if rng.random() < 0.5:
            val |= 1 << v
    for h, (pm, pr) in piv.items():
        if pr ^ (bin(pm & val & ~(1 << h)).count("1") & 1):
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


def in_span(vs, v):
    return rank(list(vs) + [v]) == rank(list(vs))


st = dict(shapes=0, members=0, cycles=0, left_ok=0, left_bad=0, zt_noT=0)
lev = {}; bad = {}
depth_hist = {}
examples = []


def note(key, k):
    bad[(key, k)] = bad.get((key, k), 0) + 1


def analyse(val):
    M = {u: rows_of(val, u) for u in range(1 << D)}
    R = [u for u in range(1, 1 << D) if rank(M[u]) <= 2]
    Rs = set(R)
    B = lambda a, b: apply(M[a], b)
    arc = lambda a, b: a != b and B(a, b) == a
    out = {u: [v for v in R if arc(u, v)] for u in R}
    inn = {v: [] for v in R}
    for u in R:
        for v in out[u]:
            inn[v].append(u)
    NN = {u: set(out[u]) | {u} for u in R}  # row of N at u: points v with B(u, v) = u (v = u included)
    cyc = set()
    for a in R:
        for b in out[a]:
            for c in out[b]:
                if a in out[c] and len({a, b, c}) == 3:
                    cyc.add(min((a, b, c), (b, c, a), (c, a, b)))
    for C in cyc:
        st["cycles"] += 1
        Cs = set(C)
        S = []
        for u in R:
            if u in Cs:
                continue
            ins = [c for c in C if u in out[c]]
            outs = [c for c in C if c in out[u]]
            if len(ins) == 1 and not outs and (u ^ ins[0]) not in Rs:
                S.append(u)
        T = [list(C), S]
        depth = 1
        k = 1
        while k < 7:
            E = [q for lv in T[:k] for q in lv]
            Es = set(E)
            if k >= 2:
                earlier = [q for lv in T[:k - 1] for q in lv]
                ear = set(earlier)
                prev = set(T[k - 1])
                Lk = []; Tk = []; Zk = []
                for v in R:
                    if v in Es:
                        continue
                    hp = [q for q in inn[v] if q in prev]
                    if len(hp) % 2 == 1 and all(B(v, q) == 0 for q in earlier):
                        Zk.append(v)
                    if len(hp) != 1:
                        continue
                    if any(v in out[c] or c in out[v] for c in C):
                        continue
                    if any(q in Es for q in out[v]) or any(q in ear for q in inn[v]):
                        continue
                    Lk.append(v)
                    if (v ^ hp[0]) not in Rs:
                        Tk.append(v)
                if not Zk and not Tk:
                    break
                T.append(Tk); depth = k
                lev[k] = lev.get(k, 0) + 1
                nfail = any(in_span(E, v) for v in Zk)
                if nfail:
                    note("N", k)
                if not (sorted(Zk) == sorted(Tk) == sorted(Lk)):
                    note("ZLT", k)
                if not Tk:
                    st["zt_noT"] += 1
            else:
                lev[1] = lev.get(1, 0) + 1
                nfail = False
            E2 = E + T[k]
            E2s = set(E2)
            ifail = rank(E2) != len(E2)
            if ifail:
                note("I", k)
            acc = {}
            for u in E2:
                for v in NN[u]:
                    acc[v] = acc.get(v, 0) ^ 1
            lhs = sorted(v for v, b in acc.items() if b)
            Tks = set(T[k])
            Zn = sorted(v for v in R if v not in E2s and all(B(v, q) == 0 for q in E) and sum(1 for q in inn[v] if q in Tks) % 2 == 1)
            ffail = lhs != Zn
            if ffail:
                note("F", k)
                if len(examples) < 4:
                    examples.append((k, ifail, nfail, len(lhs), len(Zn)))
            if ifail or nfail:
                note("F_fails_given_IN_fail" if ffail else "F_holds_given_IN_fail", k)
            if not T[k]:
                break
            k += 1
        allv = [q for lv in T[:depth + 1] for q in lv]
        acc = {}
        for u in allv:
            for v in NN[u]:
                acc[v] = acc.get(v, 0) ^ 1
        if any(acc.values()):
            st["left_bad"] += 1
        else:
            st["left_ok"] += 1
        depth_hist[depth] = depth_hist.get(depth, 0) + 1


TWIN = len(sys.argv) > 5 and sys.argv[5] == "twin"
TRIPLE = len(sys.argv) > 5 and sys.argv[5] == "triple"
if TRIPLE:
    par = {3: 0, 4: 3, 5: 3}; level = {0: 0, 1: 0, 2: 0, 3: 1, 4: 2, 5: 2}
    sol = solve_shape(par, level, False, True)
    if sol is None:
        print("triple system inconsistent")
    else:
        piv, free = sol
        print("triple family: free", len(free))
        tally = {}
        for m in range(members):
            val = sample(piv, free)
            MM = {u: rows_of(val, u) for u in range(1 << D)}
            R2 = {u for u in range(1, 1 << D) if rank(MM[u]) <= 2}
            ss, w1, w2 = 8, 16, 32
            w3 = w1 ^ w2 ^ ss
            key = (all(q in R2 for q in (1, 2, 4, ss, w1, w2, w3)), (ss ^ 1) in R2, tuple((w ^ ss) in R2 for w in (w1, w2, w3)))
            tally[key] = tally.get(key, 0) + 1
            st["members"] += 1
            analyse(val)
        print("triple tally (all in R_2, s + x in R_2, w_i + s in R_2 for i = 1, 2, 3):", sorted(tally.items()))
    shapes = 0
for sh in range(shapes):
    if TWIN:
        par = {3: 0, 4: 0, 5: 3}; level = {0: 0, 1: 0, 2: 0, 3: 1, 4: 1, 5: 2}
        sol = solve_shape(par, level, True)
        if sol is None:
            print("twin system inconsistent"); break
        st["shapes"] += 1
        piv, free = sol
        print("twin family: free", len(free))
        for m in range(members):
            st["members"] += 1
            analyse(sample(piv, free))
        break
    # random shape: each basis vector 3..D-1 becomes a node (prob 0.85) with a random earlier parent biased to deep nodes
    par = {}; level = {0: 0, 1: 0, 2: 0}
    planted = [0, 1, 2]
    for v in range(3, D):
        if rng.random() < 0.15:
            continue
        cand = planted[:]
        deep = max(level[q] for q in cand)
        if rng.random() < 0.6:
            cand = [q for q in cand if level[q] == deep] or cand
        p = rng.choice(cand)
        par[v] = p; level[v] = level[p] + 1; planted.append(v)
    sol = solve_shape(par, level)
    if sol is None:
        continue
    st["shapes"] += 1
    piv, free = sol
    for m in range(members):
        st["members"] += 1
        analyse(sample(piv, free))
print("D=%d" % D, st)
print("depth histogram", sorted(depth_hist.items()))
print("levels", sorted(lev.items()))
print("failures", sorted(bad.items()))
print("F failure examples (k, I fails, N fails, |lhs|, |Z(k+1)|)", examples)
