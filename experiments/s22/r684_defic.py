# Round 684: nu_ind = d - (minimum number of a-groups to delete so that a perfect induced matching exists),
# each test a 2-SAT instance (R146). Check against brute-force nu_ind.
import sys, random, itertools, time
from collections import Counter
import r663_claw as R
from r683_pim import twosat
def nu_by_deficiency(H):
    H, dims = R.relabel(H); d = dims[0]
    for k in range(d + 1):
        for U in itertools.combinations(range(d), k):
            Z = [x for x in H if x[0] not in U]
            if not Z: return 0
            Z2, d2 = R.relabel(Z)
            if twosat(Z2, d2[0]): return d - k
    return 0
if __name__ == '__main__':
    rng = random.Random(int(sys.argv[1])); t0 = time.time(); st = Counter()
    while time.time() - t0 < float(sys.argv[2]):
        n = rng.randint(3, 7); m = rng.randint(3, min(14, n * n)); H = set()
        while len(H) < m:
            a, b = rng.randrange(n), rng.randrange(n); H.add((a, b, 3 * n - a - b))
        H = list(H)
        if max(max(Counter(e[f] for e in H).values()) for f in range(3)) > 2: continue
        H, dims = R.relabel(H)
        a, b = R.nuind(H), nu_by_deficiency(H); st[a == b] += 1
        st[('deficiency', dims[0] - a)] += 1
        if a != b: print('MISMATCH', H, a, b, flush=True)
    print('STATS', dict(st))
