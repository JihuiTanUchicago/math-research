# Round 1088: test the claim "concise T with all sides >= 2 and some side >= 3 has Q_F(T) >= 2" on all 0/1 tensors of
# format 2x2x3 (and permutations via role choice): for each concise one, compute the generic span dimension with the
# side of size 3 in role b, and try the explicit witness construction of R237; report any concise tensor without witness.
import random, itertools, sys
sys.path.insert(0, "experiments/s29")
import importlib.util
spec = importlib.util.spec_from_file_location("w", "experiments/s29/r1087_witness.py")
src = open("experiments/s29/r1087_witness.py").read().split("rng = random.Random(7)")[0]
ns = {}; exec(src, ns)
perm_tensor, G_dim, witness, rank = ns["perm_tensor"], ns["G_dim"], ns["witness"], ns["rank"]
def concise(T):
    na, nb, nc = len(T), len(T[0]), len(T[0][0])
    fa = [[T[i][j][k] for j in range(nb) for k in range(nc)] for i in range(na)]
    fb = [[T[i][j][k] for i in range(na) for k in range(nc)] for j in range(nb)]
    fc = [[T[i][j][k] for i in range(na) for j in range(nb)] for k in range(nc)]
    return rank(fa) == na and rank(fb) == nb and rank(fc) == nc
rng = random.Random(3)
dims = (2, 3, 2)   # side 3 in position b
count = bad = 0; maxg = {}
for bits in range(1 << 12):
    vals = [(bits >> t) & 1 for t in range(12)]
    T = [[[vals[(i*3 + j)*2 + k] for k in range(2)] for j in range(3)] for i in range(2)]
    if not concise(T): continue
    count += 1
    g = G_dim(T, rng, trials=4)
    maxg[g] = maxg.get(g, 0) + 1
    w = witness(T, rng, tries=300) if g >= 3 else None
    if w is None:
        bad += 1
        if bad <= 5: print("no witness found:", T, "span dim", g)
    else:
        P, D = w
        assert D == P*P and P != 0
print(f"format 2x3x2: {count} concise 0/1 tensors; span-dimension histogram {maxg}; without witness: {bad}")
