# Round 674: leaf rule test. For a leaf x (one shared value, with neighbour y), is Q(Z) <= 1 + Q(Z - x - y)?
# (Q(Z - x) <= Q(Z) always for a cell with a private value: zeroing that value is a restriction.)
import sys, random, time
from collections import Counter
import r663_claw as R
if __name__ == '__main__':
    R.TIGHT = sys.argv[3] == 'tight'
    rng = random.Random(int(sys.argv[1])); T = float(sys.argv[2]); t0 = time.time(); st = Counter()
    while time.time() - t0 < T:
        n = rng.randint(4, 7); m = rng.randint(5, 8)
        H, N = R.gen(rng, n, m)
        if H is None: continue
        leaves = [x for x in H if len(N[x]) == 1]
        if not leaves: continue
        vi = R.nuind(H); q = R.Q(H, vi)
        for x in leaves[:2]:
            y = next(iter(N[x])); rest = [c for c in H if c not in (x, y)]
            ok = R.Qge(rest, q - 1); st[('leaf rule', ok)] += 1
            if not ok: print('FAIL', H, x, y, q, flush=True)
    print('STATS', dict(st))
