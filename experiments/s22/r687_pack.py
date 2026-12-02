# Round 687: deficiency def(Z) = d - nu_ind = minimum number of a-groups to delete to reach a PIM (hitting).
# Packing: maximum number of pairwise group-disjoint sub-supports Z[P_j] without PIM. Is def = packing?
import sys, random, itertools, time
from collections import Counter
import r663_claw as R
from r683_pim import twosat
from r684_defic import nu_by_deficiency
def has_pim(H, P):
    Z = [x for x in H if x[0] in P]
    if not Z: return True
    Z2, d2 = R.relabel(Z); return twosat(Z2, d2[0])
def packing(H, d):
    # minimal obstructions as group sets (enumerate subsets up to size 5), then max disjoint family
    obs = []
    for s in range(1, min(d, 5) + 1):
        for P in itertools.combinations(range(d), s):
            if not has_pim(H, set(P)) and not any(set(o) <= set(P) for o in obs): obs.append(P)
    best = 0
    def rec(i, used, cnt):
        nonlocal best
        best = max(best, cnt)
        for j in range(i, len(obs)):
            if not used & set(obs[j]): rec(j + 1, used | set(obs[j]), cnt + 1)
    rec(0, set(), 0); return best
rng = random.Random(int(sys.argv[1])); t0 = time.time(); st = Counter(); ex = []
while time.time() - t0 < float(sys.argv[2]):
    n = rng.randint(3, 7); m = rng.randint(4, min(14, n * n)); H = set()
    while len(H) < m:
        a, b = rng.randrange(n), rng.randrange(n); H.add((a, b, 3 * n - a - b))
    H = list(H)
    if max(max(Counter(e[f] for e in H).values()) for f in range(3)) > 2: continue
    H, dims = R.relabel(H); d = dims[0]
    df = d - nu_by_deficiency(H)
    if df == 0: continue
    pk = packing(H, d); st[(df, pk)] += 1
    if df != pk and len(ex) < 3: ex.append(H)
print('STATS (deficiency, packing):', dict(sorted(st.items()))); print('examples with gap:', ex)
