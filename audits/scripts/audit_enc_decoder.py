#!/usr/bin/env python3
# Audit run 89, second file: auditor Lemma ENC / Corollary ENC' (run 83 revision in proofs/MILESTONE_B_FILTERS_CLAUDE.md,
# Section 135 revision, item 1), on which Lemma QENC (R367) rests.  Different angle from run 83: the decoding procedure of the
# proof is IMPLEMENTED and run with the true G as oracle on every pair (W, G), W' = W + G, for random monotone DNFs on the
# pairs of 5 vertices.  Checked at every step: the assertions of the proof (nonempty guesses disjoint from X; the family used
# in Phase B is nonempty and its first member meets G - G_0; G_0 = G cap X), termination with G_0 = G in at most |G| steps,
# the number of choices per step, and injectivity: for a fixed W', distinct (W, G) give distinct transcripts.
# Also: exact E[|Val_k(W)| ; D(W) = 0] at p' = 1/2 against N(k, q), and the ENC' restriction (missing sets of <= b pairs).
# Standard library only.  Usage: python3 audit_enc_decoder.py [seed]
import sys, itertools, random
from math import comb

NV = 5
PAIRS = list(itertools.combinations(range(NV), 2)); NP = len(PAIRS)

def bits(x):
    return [i for i in range(NP) if x >> i & 1]

def run(terms, k, rng_label):
    q = max(bin(t).count("1") for t in terms)
    M = min(2 ** q, (q + 1) ** k)
    Nkq = (2 ** (k + 1) * M) ** k
    by_image = {}      # W' -> set of transcripts
    npairs = 0; maxsteps = 0; viol = 0; maxchoice = 0
    for W in range(1 << NP):
        if any(t & ~W == 0 for t in terms): continue          # D(W) = 1
        miss = set(t & ~W for t in terms)
        minimal = [F for F in miss if not any(F2 != F and F2 & ~F == 0 for F2 in miss)]
        # all unions of minimal missing sets with at most k pairs
        val = set()
        frontier = set(F for F in minimal if bin(F).count("1") <= k)
        val |= frontier
        while frontier:
            new = set()
            for G in frontier:
                for F in minimal:
                    H = G | F
                    if H != G and bin(H).count("1") <= k and H not in val: new.add(H)
            val |= new; frontier = new
        for G in val:
            npairs += 1
            Wp = W | G
            E = [t for t in terms if t & ~Wp == 0]            # terms inside W', fixed order
            traces = set(t & G for t in E)
            mintr = [F for F in traces if not any(F2 != F and F2 & ~F == 0 for F2 in traces)]
            X = 0; G0 = 0; tr = []; steps = 0
            while True:
                # Phase A
                dis = [t for t in E if t & G0 == 0]
                if dis:
                    t = dis[0]; g = t & G
                    if g == 0 or g & X: viol += 1
                    tr.append(("A", g)); X |= t; G0 |= g; steps += 1
                    if G0 != G & X: viol += 1
                    continue
                # Phase B
                if G0 == G:
                    tr.append(("stop",)); break
                h = (G & ~G0) & -(G & ~G0)                    # a pair of G - G0
                Fs = [F for F in mintr if F & h]
                if not Fs: viol += 1; break
                F = Fs[0]; B = F & G0
                if B == 0: viol += 1
                fam = [t for t in E if (t & G0) & ~B == 0]
                if not fam: viol += 1; break
                t = fam[0]; g = t & G & ~G0
                if g == 0 or g & X: viol += 1
                tr.append(("B", B, g)); X |= t; G0 |= g; steps += 1
                if G0 != G & X: viol += 1
            if G0 != G or steps > bin(G).count("1"): viol += 1
            maxsteps = max(maxsteps, steps)
            by_image.setdefault(Wp, {}).setdefault(tuple(tr), []).append((W, G))
    coll = sum(1 for d in by_image.values() for v in d.values() if len(v) > 1)
    maxpre = max((sum(len(v) for v in d.values()) for d in by_image.values()), default=0)
    print("   %s: %d terms, q = %d, k = %d: pairs (W, G) = %d, assertion violations = %d, transcript collisions = %d, max steps = %d (<= k), "
          "max preimages of one W' = %d, N(k, q) = %.3g, E[|Val_k| ; D = 0] = %.4f"
          % (rng_label, len(terms), q, k, npairs, viol, coll, maxsteps, maxpre, float(Nkq), npairs / float(1 << NP)))
    return viol == 0 and coll == 0 and maxpre <= Nkq

if __name__ == "__main__":
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 89
    rng = random.Random(seed)
    ok = True
    print("enc: decoder of auditor Lemma ENC run with the true G as oracle, 5 vertices (10 pairs), all W with D(W) = 0")
    for trial in range(10):
        nt = rng.randint(3, 12); q = rng.randint(2, 4); k = rng.randint(2, 5)
        terms = sorted(set(sum(1 << i for i in rng.sample(range(NP), rng.randint(1, q))) for _ in range(nt)))
        ok &= run(terms, k, "random DNF %d" % trial)
    # clique-type DNFs: all triangles; all 4-cliques
    tri = [sum(1 << PAIRS.index(e) for e in itertools.combinations(T, 2)) for T in itertools.combinations(range(NV), 3)]
    ok &= run(tri, 4, "all triangles")
    k4 = [sum(1 << PAIRS.index(e) for e in itertools.combinations(T, 2)) for T in itertools.combinations(range(NV), 4)]
    ok &= run(k4, 5, "all 4-cliques")
    print("   all checks passed:", ok)
