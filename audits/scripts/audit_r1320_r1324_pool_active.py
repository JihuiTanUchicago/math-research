# Auditor script (run 90): Sections 181, 182, 183 of proofs/MILESTONE_B_FILTERS_CLAUDE.md.
# Part 1 (usage: python3 audit_r1320_r1324_pool_active.py pool DIR): pool the outputs of
#   experiments/s41/r1322_majmaj_tail.py 40 m 12000 seed v0   over seeds (files DIR/a_*.txt: m=40,v0=5; b_*: m=400,v0=5; c_*: m=40,v0=7)
#   and report the pooled signed tail, its standard error, chi^2 of the per-seed z values, and the mean ratio.
# Part 2 (usage: ... active): independent count of active inner gates (pairs listed explicitly, no matrix slicing)
#   with the empirical exponential moments E 2^|S|, E 4^|S| of condition (A) of Theorem CTC.
import sys, re, glob, math, random
def pool(d):
    for tag, name in (("a", "m=40  v0=5"), ("b", "m=400 v0=5"), ("c", "m=40  v0=7")):
        E = []; SE = []; A = []
        for fn in sorted(glob.glob(d + "/" + tag + "_*.txt")):
            s = open(fn).read()
            g = re.search(r"N\*E\[tail\]=(\S+) \(se (\S+),.*N\*E\|tail\|=(\S+) ratio", s)
            E.append(float(g.group(1))); SE.append(float(g.group(2))); A.append(float(g.group(3)))
        k = len(E); mean = sum(E) / k; se = math.sqrt(sum(x * x for x in SE)) / k; ab = sum(A) / k
        chi = sum((e / s) ** 2 for e, s in zip(E, SE))
        print(f"{name}: seeds={k} pooled N*E[tail]={mean:.1f} (se {se:.1f}, {abs(mean)/se:.2f} se), mean N*E|tail|={ab:.0f}, "
              f"pooled ratio={abs(mean)/ab:.3f} (noise level {se/ab:.3f}), chi2 of z={chi:.1f} on {k} df, "
              f"mean of per-seed ratios={sum(abs(e)/a for e, a in zip(E, A))/k:.3f}, max |z|={max(abs(e)/s for e, s in zip(E, SE)):.1f}")
def active():
    rnd = random.Random(90)
    for n, m, samples in ((60, 60, 300), (120, 120, 200)):
        kappa = math.log(n)
        S = [[rnd.random() < 0.5 for _ in range(n)] for _ in range(m)]
        def graph():
            return [[(rnd.random() < 0.5) if i < j else False for j in range(n)] for i in range(n)]
        def cnts(A):
            # per-vertex bitmask rows, popcount of row & mask
            rows = [sum(1 << j for j in range(i + 1, n) if A[i][j]) for i in range(n)]
            out = []
            for s in S:
                mask = sum(1 << j for j in range(n) if s[j])
                out.append(sum(bin(rows[i] & mask).count("1") for i in range(n) if s[i]))
            return out
        pil = [cnts(graph()) for _ in range(60)]
        theta = []
        for i in range(m):
            col = sorted(p[i] for p in pil); theta.append((col[29] + col[30]) / 2 + 1)
        acts = []
        for _ in range(samples):
            A = graph(); c = cnts(A)
            K = [v for v in range(n) if rnd.random() < kappa / n]
            a = 0
            for i in range(m):
                Ks = [v for v in K if S[i][v]]
                reach = sum(1 for x in range(len(Ks)) for y in range(x + 1, len(Ks)) if not A[Ks[x]][Ks[y]])
                d = theta[i] - c[i]
                if 0 < d <= reach: a += 1
            acts.append(a)
        mean = sum(acts) / samples
        print(f"n={n} m={m}: mean active={mean:.3f}, mean/(ln n)^2={mean/kappa**2:.3f}, Pr[>=1]={sum(a>=1 for a in acts)/samples:.3f}, "
              f"max={max(acts)}, E 2^|S|={sum(2.0**a for a in acts)/samples:.3g}, E 4^|S|={sum(4.0**a for a in acts)/samples:.3g}", flush=True)
if sys.argv[1] == "pool": pool(sys.argv[2])
else: active()
