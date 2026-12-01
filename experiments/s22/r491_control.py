import ast, time
import r488
r488.N = 10
lines = [l for l in open('r491_orbits7.txt') if l[0].isdigit() and '[' in l]
for i in (5, 4, 1):
    T = ast.literal_eval(lines[i][lines[i].index('['):lines[i].index(']') + 1]); Tb = {sum(1 << a for a in m) for m in T}
    for skip in (False, True):
        r488.SKIP_RANK4 = skip; t0 = time.time()
        r = r488.decide(Tb | {7 << 7}, Tb, V1=list(range(7)), V2=[7, 8, 9])
        print(f'CONTROL class {i} (s=1) + xuv, 2 pairs, rank4 path {"OFF" if skip else "ON"}: {r[0]} ({time.time()-t0:.1f}s)', flush=True)
