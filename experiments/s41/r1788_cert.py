"""Round 1788 (R828): inconsistency certificates for dependent directed cycles (C1538). Setting of r1787_depcycle.py: c_0..c_(L-2) basis of F2^(L-1),
c_(L-1) = sum over S (|S| >= 2), conditions grouped per node j: A_j (arc B(c_j, c_(j+1)) = c_j) and I_j (im M_(c_j) in span(c_j, c_(j-1))).
Mode cert: for every S, a minimal set of groups that is still inconsistent (greedy deletion), summarised by the pattern of used groups.
Mode two: corank-two dependencies, c_(L-2) = sum over S1 and c_(L-1) = sum over S2 on a basis c_0..c_(L-3) (dimension L - 2), all pairs (S1, S2) with
the L points pairwise distinct and nonzero; reports consistent systems.
Usage: python3 r1788_cert.py cert L ; python3 r1788_cert.py two L [maxpairs seed]"""
import sys
import random

mode, L = sys.argv[1], int(sys.argv[2])
D = L - 1 if mode == "cert" else L - 2
pairs = [(a, b) for a in range(D) for b in range(a + 1, D)]
pidx = {pq: t for t, pq in enumerate(pairs)}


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


def groups(c):
    G = {}
    for j in range(L):
        u, v = c[j], c[(j + 1) % L]
        G[("A", j)] = [(mask, const ^ ((u >> k) & 1)) for k, (mask, const) in enumerate(Bexpr(u, v))]
        sv = [c[j], c[j - 1]]
        ann = [f for f in range(1, 1 << D) if all(bin(f & h).count("1") % 2 == 0 for h in sv)]
        basis = []; pv = {}
        for f in ann:
            h0 = f
            while h0:
                h = h0.bit_length() - 1
                if h in pv:
                    h0 ^= pv[h]
                else:
                    pv[h] = h0; basis.append(f); break
        rows = []
        for e in range(D):
            ex = Bexpr(c[j], 1 << e)
            for f in basis:
                mask = 0; const = 0
                for k in range(D):
                    if (f >> k) & 1:
                        mask ^= ex[k][0]; const ^= ex[k][1]
                rows.append((mask, const))
        G[("I", j)] = rows
    return G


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


if mode == "cert":
    pat = {}
    sizes = {}
    for S in range(1, 1 << D):
        if bin(S).count("1") < 2:
            continue
        c = [1 << i for i in range(D)] + [S]
        G = groups(c)
        keep = list(G)
        assert not consistent([r for g in keep for r in G[g]])
        for g in list(keep):
            trial = [h for h in keep if h != g]
            if not consistent([r for h in trial for r in G[h]]):
                keep = trial
        # describe used groups relative to the dependency: node L-1 is the dependent one
        desc = tuple(sorted(keep))
        sizes[len(keep)] = sizes.get(len(keep), 0) + 1
        key = tuple(sorted(set((g[0], "dep" if g[1] == L - 1 else ("next" if g[1] == 0 else ("prev" if g[1] == L - 2 else ("inS" if (S >> g[1]) & 1 else "out")))) for g in keep)))
        pat[key] = pat.get(key, 0) + 1
    print("L=%d: minimal certificate sizes (number of groups): %s" % (L, sorted(sizes.items())))
    for k, v in sorted(pat.items(), key=lambda t: -t[1])[:12]:
        print("  pattern", k, v)
else:
    maxpairs = int(sys.argv[3]) if len(sys.argv) > 3 else 0
    rng = random.Random(int(sys.argv[4]) if len(sys.argv) > 4 else 1)
    cand = [S for S in range(1, 1 << D) if bin(S).count("1") >= 2]
    allp = [(a, b) for a in cand for b in cand if a != b]
    if maxpairs and len(allp) > maxpairs:
        allp = rng.sample(allp, maxpairs)
    tot = 0; cons = 0
    for S1, S2 in allp:
        c = [1 << i for i in range(D)] + [S1, S2]
        tot += 1
        G = groups(c)
        if consistent([r for g in G for r in G[g]]):
            cons += 1
            print("consistent corank-two dependency:", bin(S1), bin(S2))
    print("L=%d d=%d: corank-two systems %d (all pairs: %s), consistent %d" % (L, D, tot, "yes" if not maxpairs or len(cand) ** 2 - len(cand) <= maxpairs else "sampled", cons))
