"""Round 491: ADD-K2 for the 6 nondegenerate GL7(F2)-orbits (degenerate ones are covered by R088)."""
import ast, time, sys
import r488
r488.N = 10
from r487 import sat_decomp, check
lines = [l for l in open('r491_orbits7.txt') if l[0].isdigit() and '[' in l]
S_OF = {3: 2, 5: 1, 6: 2, 7: 2, 9: 2, 10: 2}
for i in map(int, sys.argv[1:]):
    T = ast.literal_eval(lines[i][lines[i].index('['):lines[i].index(']') + 1])
    Tb = {sum(1 << a for a in m) for m in T}
    S = Tb | {(1 << 7) | (1 << 8) | (1 << 9)}
    t0 = time.time()
    if S_OF[i] == 1:
        d = sat_decomp({frozenset(m) for m in T} | {frozenset((7, 8, 9))}, 10, 1)
        res = 'plain SAT 1 pair: ' + ('SAT -> COUNTEREXAMPLE' if d else 'UNSAT')
    else:
        r488.VERBOSE = True
        res = 'structured 2 pairs: ' + r488.decide(S, Tb, V1=list(range(7)), V2=[7, 8, 9])[0]
    print(f'class {i}: s(T)={S_OF[i]}, S=T+xuv: {res} ({time.time()-t0:.1f}s)', flush=True)
