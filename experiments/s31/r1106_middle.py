# Round 1106: Monte Carlo of middle-gate survival in random depth-three circuits under the block restriction.
# Bound tested: E[#non-constant middle gates] <= sum_m sum_{b in in(m)} Pr[b non-constant] <= W_mid * 3k(k+1)/sqrt(L).
import random, math, itertools
def run(rnd, k, L, s, t, fan_b, fan_m, trials):
    nvar = k * L
    B = []
    for _ in range(s):
        sup = rnd.sample(range(nvar), fan_b); w = {v: rnd.gauss(0, 1) for v in sup}
        B.append((w, sum(w.values()) / 2 + rnd.gauss(0, 0.5)))
    M = []
    for _ in range(t):
        sup = rnd.sample(range(s), fan_m); w = {b: rnd.gauss(0, 1) for b in sup}
        M.append((w, sum(w.values()) / 2 + rnd.gauss(0, 0.3)))
    tot_b = tot_m = 0
    for _ in range(trials):
        live = [i * L + rnd.randrange(L) for i in range(k)]
        fixed = {v: rnd.randint(0, 1) for v in range(nvar) if v not in live}
        zs = list(itertools.product((0, 1), repeat=k))
        def bval(b, z):
            w, th = B[b]; tot = 0.0
            for v, wv in w.items():
                tot += wv * (z[live.index(v)] if v in live else fixed[v])
            return tot >= th
        bt = [[bval(b, z) for z in zs] for b in range(s)]
        tot_b += sum(1 for b in range(s) if len(set(bt[b])) > 1)
        for (w, th) in M:
            vals = [sum(wv * bt[b][zi] for b, wv in w.items()) >= th for zi in range(len(zs))]
            tot_m += len(set(vals)) > 1
    Eb = tot_b / trials; Em = tot_m / trials; Wmid = t * fan_m
    return Eb, Em, Wmid * 3 * k * (k + 1) / math.sqrt(L), s * 3 * k * (k + 1) / math.sqrt(L)
rnd = random.Random(3); out = []
for k, L, s, t, fb, fm in [(2, 16, 40, 40, 6, 5), (2, 64, 40, 40, 20, 5), (2, 256, 40, 40, 60, 5), (3, 64, 60, 60, 30, 10), (2, 256, 60, 60, 300, 30)]:
    Eb, Em, bm, bb = run(rnd, k, L, s, t, fb, fm, 120)
    out.append(f"k={k} L={L} s={s} t={t} fan_b={fb} fan_m={fm}: E[surv bottom]={Eb:.2f} (bound {bb:.1f}), E[surv middle]={Em:.2f} (bound {bm:.1f})")
    print(out[-1], flush=True)
open('r1106_out.txt', 'w').write("\n".join(out) + "\n")
