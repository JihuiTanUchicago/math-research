"""Round 535b: structured antichain instance T = sum_{a,b} x_a y_b z_{n-1-a} w_{n-1-b} (support antichain).
Expected: partition rank 1 via (2,2) split {1,3}|{2,4}, but slice cover n. So the antichain/hitting lower bound fails for partition rank."""
import itertools, sys
sys.argv=['x','0','2','0','0.1']
exec(open('r535_prk.py').read().split('rng = random')[0])
for n in (2,3):
    T={(a,b,n-1-a,n-1-b) for a in range(n) for b in range(n)}
    p,ty=prk(T,n); print(f'n={n} |T|={len(T)} antichain={antichain(T)} partition rank {p} types {ty} slice cover {slice_cover(T,n)}',flush=True)
    # slice-only rank (types 0..3 only)
    for s in range(1,7):
        if any(ok(T,n,[SPLITS[t] for t in ty2]) for ty2 in itertools.combinations_with_replacement(range(4),s)):
            print(f'  slice rank (only (1,3) terms) = {s}',flush=True); break
