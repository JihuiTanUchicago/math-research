"""Round 1772 (R812): can two distinct directed cycles (lengths L1, L2) of the arc graph on R_2 share a node?
By R809 (c) the union spans a B-closed subspace W, and B on W is a normal form of dimension r in which every cycle point p satisfies
im M_p (on W) inside span(p, pred(p)) (R807 (i)) and every arc p -> s gives B(p, s) = p.
For every sharing pattern and every configuration of the m union points as distinct nonzero vectors spanning F2^r (r from 2 to m, up to basis choice:
r of the points form the basis, the others are arbitrary vectors), these conditions are LINEAR in the unknown products B(e_i, e_j) (i < j);
we solve the system over F2. A consistent system means a configuration survives (necessary conditions only).
Usage: python3 r1772_share.py L1 L2 rmin"""
import sys
import itertools

L1, L2, rmin = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])


def solve(rows, nvars):
    """rows: list of (mask, rhs); return True if consistent"""
    piv = {}
    for mask, rhs in rows:
        while mask:
            h = mask.bit_length() - 1
            if h in piv:
                pm, pr = piv[h]; mask ^= pm; rhs ^= pr
            else:
                piv[h] = (mask, rhs); break
        if mask == 0 and rhs:
            return False
    return True


def patterns(L1, L2):
    c1 = list(range(L1))
    seen = set()
    newl = list(range(L1, L1 + L2))
    for s in range(1, min(L1, L2) + 1):
        for shared in itertools.combinations(c1, s):
            for pos in itertools.permutations(range(L2), s):
                seq = [None] * L2
                for lab, p in zip(shared, pos):
                    seq[p] = lab
                k = 0
                for i in range(L2):
                    if seq[i] is None:
                        seq[i] = newl[k]; k += 1
                # canonical rotation of cycle 2
                rots = [tuple(seq[i:] + seq[:i]) for i in range(L2)]
                key = min(rots)
                if key in seen:
                    continue
                seen.add(key)
                # skip identical directed cycle
                if L1 == L2 and set(seq) == set(c1):
                    if any(tuple(c1) == r for r in rots):
                        continue
                yield c1, list(key)


def check(c1, c2, rmin):
    labels = sorted(set(c1) | set(c2)); m = len(labels); idx = {l: i for i, l in enumerate(labels)}
    arcs = set(); pred = {}
    for c in (c1, c2):
        L = len(c)
        for i in range(L):
            a, b = c[i], c[(i + 1) % L]
            arcs.add((a, b))
            pred.setdefault(b, set()).add(a)
    survivors = 0; tested = 0
    for r in range(max(2, rmin), m + 1):
        nv = r * (r - 1) // 2 * r  # unknown bit (i, j, k) for i < j
        pairs = [(i, j) for i in range(r) for j in range(i + 1, r)]
        pidx = {p: t for t, p in enumerate(pairs)}

        def var(i, j, k):
            if i > j:
                i, j = j, i
            return pidx[(i, j)] * r + k
        for basis in itertools.combinations(range(m), r):
            others = [t for t in range(m) if t not in basis]
            for vals in itertools.product(range(1, 1 << r), repeat=len(others)):
                vec = {}
                for b_i, t in enumerate(basis):
                    vec[t] = 1 << b_i
                for t, v in zip(others, vals):
                    vec[t] = v
                if len(set(vec.values())) < m:
                    continue
                tested += 1
                # B(u, w) as affine-linear expression: for each output bit k, (mask, const)
                def Bexpr(u, w):
                    out = []
                    for k in range(r):
                        mask = 0; const = 0
                        for i in range(r):
                            if not (u >> i) & 1:
                                continue
                            for j in range(r):
                                if not (w >> j) & 1:
                                    continue
                                if i == j:
                                    if k == i:
                                        const ^= 1
                                else:
                                    mask ^= 1 << var(i, j, k)
                        out.append((mask, const))
                    return out
                rows = []
                for (a, b) in arcs:
                    pa, pb = vec[idx[a]], vec[idx[b]]
                    for k, (mask, const) in enumerate(Bexpr(pa, pb)):
                        rows.append((mask, const ^ ((pa >> k) & 1)))
                # image constraint: B(p, e_j) in span(p, q) for each predecessor q of p (if two predecessors, both spans must hold)
                for lab in labels:
                    p = vec[idx[lab]]
                    for q_lab in pred.get(lab, ()):
                        q = vec[idx[q_lab]]
                        # linear functionals vanishing on span(p, q): complete a basis of the annihilator
                        ann = [f for f in range(1, 1 << r) if bin(f & p).count("1") % 2 == 0 and bin(f & q).count("1") % 2 == 0]
                        for j in range(r):
                            ex = Bexpr(p, 1 << j)
                            for f in ann:
                                mask = 0; const = 0
                                for k in range(r):
                                    if (f >> k) & 1:
                                        mask ^= ex[k][0]; const ^= ex[k][1]
                                rows.append((mask, const))
                if solve(rows, nv):
                    survivors += 1
                    if survivors <= 3:
                        print("    survivor: r=%d basis %s vectors %s" % (r, [labels[t] for t in basis], {labels[t]: bin(vec[t]) for t in range(m)}))
    return tested, survivors


tot_p = 0; tot_s = 0
for c1, c2 in patterns(L1, L2):
    tested, surv = check(c1, c2, rmin)
    tot_p += 1; tot_s += (surv > 0)
    print("pattern C1=%s C2=%s: configurations %d, surviving %d" % (c1, c2, tested, surv))
print("L1=%d L2=%d rmin=%d: patterns %d, patterns with a surviving configuration %d" % (L1, L2, rmin, tot_p, tot_s))
