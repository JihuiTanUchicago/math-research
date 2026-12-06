# Round 1103: Monte Carlo check of Lemma A'' : Pr_R[g|R depends on >= 2 live variables]
#   <= sum_{i*} sum_{i' != i*} (f_{i'}/L) * 3(k+1) sqrt(f_{i*}) / L <= 3(k+1) sqrt(k) f^{3/2} / L^2,
# for LTFs whose support in each block has size f_i (dense gaussian weights on the support).
import random, math, itertools
def trial(rnd, k, L, f, v):
    live = [rnd.randrange(L) for _ in range(k)]
    S = 0.0
    for i in range(k):
        for j in range(L):
            if j != live[i] and rnd.random() < 0.5: S += v[i][j]
    lw = [v[i][live[i]] for i in range(k)]
    theta = sum(sum(r) for r in v) / 2
    vals = {}
    for z in itertools.product((0, 1), repeat=k):
        vals[z] = S + sum(a * b for a, b in zip(z, lw)) >= theta
    dep = 0
    for i in range(k):
        if any(vals[z] != vals[z[:i] + (1 - z[i],) + z[i+1:]] for z in vals): dep += 1
    return dep >= 2
rnd = random.Random(11); out = []
for k in (2, 3):
    for L in (16, 64, 256):
        for f in (1, 4, L // 4, L):
            v = [[rnd.gauss(0, 1) if j < f else 0.0 for j in range(L)] for _ in range(k)]
            n = 3000
            p = sum(trial(rnd, k, L, f, v) for _ in range(n)) / n
            bound = 3 * (k + 1) * math.sqrt(k) * (k * f) ** 1.5 / L ** 2
            out.append(f"k={k} L={L} f_i={f}: Pr[>=2 live]={p:.4f}, bound={bound:.4f}, ratio={p/bound if bound else 0:.3f}")
            print(out[-1], flush=True)
open('r1103_out.txt', 'w').write("\n".join(out) + "\n")
