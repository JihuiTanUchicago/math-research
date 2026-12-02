# Round 665: test lemma L* (C665) over F2. For a centre z (no private value) with at least one
# non-centre neighbour: Q(Z) <= max( Q(Z - y) for non-centre y in N(z), Q(Z - {z, y}) for centre y in N(z) ).
import sys, random, time
from collections import Counter
import r663_claw as R

def centre(H, x):
    return all(sum(1 for y in H if y[f] == x[f]) == 2 for f in range(3))

if __name__ == '__main__':
    R.TIGHT = len(sys.argv) > 3 and sys.argv[3] == 'tight'
    rng = random.Random(int(sys.argv[1])); T = float(sys.argv[2]); t0 = time.time(); st = Counter()
    while time.time() - t0 < T:
        n = rng.randint(4, 7); m = rng.randint(5, min(8, 2 * n))
        H, N = R.gen(rng, n, m)
        if H is None: continue
        C = [x for x in H if centre(H, x)]
        Z = [z for z in C if any(y not in C for y in N[z]) and any(y in C for y in N[z])]
        if not Z: continue
        vi = R.nuind(H); q = R.Q(H, vi); st['cases'] += 1; st['Q==nu_ind'] += (q == vi)
        for z in Z:
            br = [[x for x in H if x != y] if y not in C else [x for x in H if x not in (y, z)] for y in N[z]]
            ok = any(R.Qge(b, q) for b in br)
            st['adj_centres_tested'] += 1; st['ok'] += ok
            print('case', H, 'z', z, 'Q', q, 'nu_ind', vi, 'Lstar', ok, flush=True)
    print('STATS', dict(st))
