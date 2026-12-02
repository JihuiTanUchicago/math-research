"""Round 577b: generic GR on the 'gap' supports of r577_sub.py (no class sub-support reaches sc): random coefficients,
exact counts over p in (23, 29, 31), GR estimate."""
import itertools, random, math
exec(open('r576_c565.py').read().split('\nrng = random')[0])
gapZ = [[(0, 1, 2), (0, 2, 1), (1, 0, 2), (1, 1, 0), (2, 0, 1)], [(0, 2, 1), (1, 1, 2), (1, 2, 0), (2, 0, 1), (2, 1, 0)]]
rng = random.Random(5)
for Z in gapZ:
    T = set(Z)
    for trial in range(3):
        coef = {c: rng.randint(1, 22) for c in T}
        ps = [23, 29, 31]; lx = [math.log(p) for p in ps]; ly = [math.log(countZc(T, coef, 3, p)) for p in ps]
        mx, my = sum(lx) / 3, sum(ly) / 3; sl = sum((a - mx) * (b - my) for a, b in zip(lx, ly)) / sum((a - mx) ** 2 for a in lx)
        print(Z, 'sc', cover(T, 3), 'GR~', round(6 - sl, 2), [round(v / math.log(p), 3) for v, p in zip(ly, ps)], flush=True)
