"""Round 496: recheck R088/R089 including non-split killers with zero reductions (gap found this round)."""
import ast, sys, time, json
import numpy as np, itertools
import r488
which = sys.argv[1]
if which == 'R088':
    r488.N = 9
    for T in ([(0,2,4),(0,2,5),(0,3,5),(1,2,5),(1,3,4)], [(0,4,5),(1,2,3)]):
        Tb = {sum(1 << a for a in m) for m in T}; t0 = time.time()
        r = r488.decide(Tb | {7 << 6}, Tb)
        print(f'R088 recheck T={T}: 2 pairs for T+xuv: {r[0]} stats={r[2]} ({time.time()-t0:.1f}s)', flush=True)
else:
    r488.N = 10
    lines = [l for l in open('r491_orbits7.txt') if l[0].isdigit() and '[' in l]
    for i in map(int, sys.argv[2:]):
        T = ast.literal_eval(lines[i][lines[i].index('['):lines[i].index(']') + 1]); Tb = {sum(1 << a for a in m) for m in T}; t0 = time.time()
        r = r488.decide(Tb | {7 << 7}, Tb, V1=list(range(7)), V2=[7, 8, 9])
        print(f'R089 recheck class {i}: 2 pairs for T+xuv: {r[0]} stats={r[2]} ({time.time()-t0:.1f}s)', flush=True)
