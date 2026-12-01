"""Round 536f: antichain union of two product blocks on different 2|2 splits (offsets searched); prk vs U1 vs cover."""
import itertools, sys
exec(open('r536_mixed.py').read().split('\nrng = random')[0])
n = int(sys.argv[1]) if len(sys.argv) > 1 else 4; seen = 0
for o in itertools.product(range(n-1), repeat=4):
    for q in itertools.product(range(n-1), repeat=4):
        B1 = {(o[0]+a, o[1]+b, o[2]+1-a, o[3]+1-b) for a in range(2) for b in range(2)}
        B2 = {(q[0]+a, q[1]+1-a, q[2]+b, q[3]+1-b) for a in range(2) for b in range(2)}
        T = B1 | B2
        if len(T) < 8 or not antichain(T) or slice_cover(T, n) < 3: continue
        sc = slice_cover(T, n); p, ty = prk_bounded(T, n, sc); u = U1(T, n, sc)
        print(f'offsets {o} {q}: antichain, cover {sc} prk {p} types {ty} U1 {u}', flush=True); seen += 1
        if seen >= 6: sys.exit()
print('none found', seen)
