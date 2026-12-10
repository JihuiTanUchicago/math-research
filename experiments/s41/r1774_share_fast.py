"""Round 1774 (R814): faster C1532 test for cycle pairs (L1, L2), combining r1772_share.py (patterns, linear conditions) with the canonical
configuration enumeration of r1773_single.py (points in label order, each a new basis vector or a combination of earlier basis vectors).
Only r >= 5 is enumerated: r <= 4 is excluded by R809 (d) (exhaustive d <= 4 data) and r <= m - 1 by the predecessor relation q2 = q + p (R809 (a)).
Prints one line per pattern (flushed), so a time-limited run reports how many patterns finished.
Usage: python3 r1774_share_fast.py L1 L2"""
import sys
import itertools
sys.setrecursionlimit(10000)
L1, L2 = int(sys.argv[1]), int(sys.argv[2])


def consistent(rows):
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
    c1 = list(range(L1)); seen = set(); newl = list(range(L1, L1 + L2))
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
                rots = [tuple(seq[i:] + seq[:i]) for i in range(L2)]
                key = min(rots)
                if key in seen:
                    continue
                seen.add(key)
                if L1 == L2 and set(seq) == set(c1) and any(tuple(c1) == r for r in rots):
                    continue
                yield c1, list(key)


def build_rows(vec_of, arcs, preds, r):
    pairs = [(a, b) for a in range(r) for b in range(a + 1, r)]
    pidx = {p: t for t, p in enumerate(pairs)}

    def var(a, b, k):
        if a > b:
            a, b = b, a
        return pidx[(a, b)] * r + k

    def Bexpr(u, w):
        out = []
        for k in range(r):
            mask = 0; const = 0
            for a in range(r):
                if (u >> a) & 1:
                    for b in range(r):
                        if (w >> b) & 1:
                            if a == b:
                                if k == a:
                                    const ^= 1
                            else:
                                mask ^= 1 << var(a, b, k)
            out.append((mask, const))
        return out
    rows = []
    for (a, b) in arcs:
        pa, pb = vec_of[a], vec_of[b]
        for k, (mask, const) in enumerate(Bexpr(pa, pb)):
            rows.append((mask, const ^ ((pa >> k) & 1)))
    for lab, qs in preds.items():
        p = vec_of[lab]
        for ql in qs:
            q = vec_of[ql]
            basis = []; pv = {}
            for f in range(1, 1 << r):
                if bin(f & p).count("1") % 2 or bin(f & q).count("1") % 2:
                    continue
                g = f
                while g:
                    h = g.bit_length() - 1
                    if h in pv:
                        g ^= pv[h]
                    else:
                        pv[h] = g; basis.append(f); break
            for j in range(r):
                ex = Bexpr(p, 1 << j)
                for f in basis:
                    mask = 0; const = 0
                    for k in range(r):
                        if (f >> k) & 1:
                            mask ^= ex[k][0]; const ^= ex[k][1]
                    rows.append((mask, const))
    return rows


tot_pat = 0; pat_surv = 0
for c1, c2 in patterns(L1, L2):
    labels = sorted(set(c1) | set(c2)); m = len(labels)
    arcs = set(); preds = {}
    for c in (c1, c2):
        for i in range(len(c)):
            a, b = c[i], c[(i + 1) % len(c)]
            arcs.add((a, b)); preds.setdefault(b, set()).add(a)
    configs = 0; surv = 0
    for r in range(5, m):
        def rec(i, vecs, dim):
            global configs, surv
            if i == m:
                if dim != r:
                    return
                configs += 1
                vec_of = {labels[t]: vecs[t] for t in range(m)}
                if consistent(build_rows(vec_of, arcs, preds, r)):
                    surv += 1
                return
            rem = m - i
            if dim < r:
                rec(i + 1, vecs + [1 << dim], dim + 1)
            if rem - 1 >= r - dim and dim >= 2:
                used = set(vecs)
                for v in range(3, 1 << dim):
                    if v in used or bin(v).count("1") < 2:
                        continue
                    rec(i + 1, vecs + [v], dim)
        rec(1, [1], 1)
    tot_pat += 1; pat_surv += (surv > 0)
    print("pattern C1=%s C2=%s: configurations (r >= 5) %d, consistent %d" % (c1, c2, configs, surv), flush=True)
print("DONE L1=%d L2=%d: patterns %d, with a consistent configuration %d" % (L1, L2, tot_pat, pat_surv), flush=True)
