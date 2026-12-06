# Round 1107: a depth-three family where middle gates survive the block restriction with probability bounded below
# (k = 1 block of length L). Bottom gates b_r = MAJ over a random half H_r of the block (r = 1..m, m = L);
# middle gate = MAJ_r b_r (threshold at m/2). Under the restriction (one live variable, rest uniform) count how often
# (i) a single bottom gate is non-constant, (ii) the middle gate is non-constant. Lemma A predicts (i) = O(1/sqrt L);
# the question is whether (ii) decays.
import random, math
def run(L, trials, seed):
    rnd = random.Random(seed); m = L
    H = [rnd.sample(range(L), L // 2) for _ in range(m)]
    Hs = [set(h) for h in H]
    sb = sm = 0
    for _ in range(trials):
        live = rnd.randrange(L); x = [rnd.randint(0, 1) for _ in range(L)]
        vals = []
        for r in range(m):
            base = sum(x[j] for j in H[r] if j != live)
            if live in Hs[r]:
                v0 = base >= L // 4 + 1 - 0; v0 = (base * 2 >= L // 2) ; v1 = ((base + 1) * 2 >= L // 2)
            else:
                v0 = v1 = (base * 2 >= L // 2)
            vals.append((v0, v1))
        sb += sum(1 for v0, v1 in vals if v0 != v1) / m
        mid0 = sum(v0 for v0, _ in vals) * 2 >= m; mid1 = sum(v1 for _, v1 in vals) * 2 >= m
        sm += (mid0 != mid1)
    return sb / trials, sm / trials
out = []
for L in (32, 64, 128, 256, 512, 1024):
    pb, pm = run(L, 3000 if L <= 256 else 1200, L)
    out.append(f"L={L}: Pr[bottom non-constant]={pb:.4f} (x sqrt L = {pb*math.sqrt(L):.2f}), Pr[middle non-constant]={pm:.4f}")
    print(out[-1], flush=True)
open('r1107_out.txt', 'w').write("\n".join(out) + "\n")
