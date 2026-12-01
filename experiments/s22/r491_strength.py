import ast, time, sys
from r487 import strength, sat_decomp
lines = [l for l in open('r491_orbits7.txt') if l[0].isdigit() and '[' in l]
idx = [int(a) for a in sys.argv[1:]]
for i, l in enumerate(lines):
    if idx and i not in idx: continue
    T = ast.literal_eval(l[l.index('['):l.index(']') + 1])
    inv = l[l.index(']') + 2:].strip()
    t0 = time.time(); s, d = strength({frozenset(m) for m in T}, 7, tmax=4)
    print(f'class {i}: T={T} inv={inv} s(T)={s} ({time.time()-t0:.1f}s)', flush=True)
