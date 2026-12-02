# Round 676: Lemma F test. For a support Z (value degree <= 2), let d = smallest dimension.
# Claim: Q(T_Z) = d (fullness, decided by the format SAT) implies nu_ind(Z) = d.
import sys, random, time
from collections import Counter
import r663_claw as R
from r675_gadget import Q_format
from r666_lin import tight_lp
if __name__ == '__main__':
    rng = random.Random(int(sys.argv[1])); T0 = float(sys.argv[2]); mode = sys.argv[3]; t0 = time.time(); st = Counter(); bad = []
    while time.time() - t0 < T0:
        n = rng.randint(3, 8); m = rng.randint(4, min(14, n * n))
        H = set()
        while len(H) < m:
            a, b = rng.randrange(n), rng.randrange(n)
            H.add((a, b, 3 * n - a - b) if mode == 'tight' else (a, b, rng.randrange(n)))
        H = list(H)
        if max(max(Counter(e[f] for e in H).values()) for f in range(3)) > 2: continue
        H, d = R.relabel(H)
        if mode == 'tight' and not tight_lp(H): continue
        full = Q_format(H)
        if not full: st['not full'] += 1; continue
        vi = R.nuind(H); ok = (vi == min(d)); st[('full', 'nu_ind == d', ok)] += 1
        if not ok and len(bad) < 3: bad.append((H, d, vi)); print('COUNTEREXAMPLE', H, d, vi, flush=True)
    print('STATS', dict(st))
