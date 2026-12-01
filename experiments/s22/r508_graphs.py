"""Round 508: 2+2 case (ii) graph killers K = P1 + P2' + span(e_i + f'_theta(i)) [+ w] (round 507 structure).
Orbit reps of P1, P2 under the full stabilizers (/tmp/stab{A,B}.pkl), all 168 thetas, all extra vectors w; each K checked to be a 6-dim
killer with K cap V1 = P1, K cap V2 = P2; then FO -> SO -> fixed SAT (budget from env), per-K log."""
import pickle, random, sys, time, os, itertools, json
import r488
from r488 import rref, xorsum, subspaces, substitute, ess_dim, is_killer
from r492_stab import act_form
from r492_split6 import fo_solutions, Tb
from r493_fixed import so_test, fixed3
r488.N = 6
TL = {'A': [(0,2,4),(0,2,5),(0,3,5),(1,2,5),(1,3,4)], 'B': [(0,4,5),(1,2,3)]}
TB = {k: {sum(1 << a for a in m) for m in v} for k, v in TL.items()}
ST = {'A': pickle.load(open('/tmp/stabA.pkl', 'rb')), 'B': pickle.load(open('/tmp/stabB.pkl', 'rb'))}
def reduce(T, P):
    img = [1 << i for i in range(6)]
    for r in rref(P): p = r.bit_length() - 1; img[p] = r ^ (1 << p)
    return substitute(T, img)
def ess_basis(R):
    lins = []
    for i in range(6):
        for j in range(i + 1, 6):
            f = 0
            for m in R:
                if m >> i & 1 and m >> j & 1: f ^= m & ~(1 << i) & ~(1 << j)
            if f: lins.append(f)
    return rref(lins)
def deficient(name, p, need):
    out = []
    for P in subspaces(list(range(6)), p):
        R = reduce(TB[name], P)
        if R and (6 - p) - ess_dim(R) >= need: out.append(sorted(rref(P)))
    return out
def orbit_reps(name, Ps):
    gens = random.Random(2).sample(ST[name], 30)
    left = set(tuple(P) for P in Ps); reps = []
    while left:
        P0 = left.pop(); reps.append(list(P0)); fr = [P0]
        while fr:
            P = fr.pop()
            for g in gens:
                Q = tuple(sorted(rref([act_form(c, g) for c in P])))
                if Q in left: left.discard(Q); fr.append(Q)
    return reps
def killers(n1, n2, P1, P2):
    R1 = reduce(TB[n1], P1); R2 = reduce(TB[n2], P2)
    e = ess_basis(R1); f = ess_basis(R2)
    assert len(e) == 3 and len(f) == 3
    fvecs = [x for x in range(1, 8)]
    bases = [p for p in itertools.permutations([xorsum(f[i] for i in range(3) if c >> i & 1) for c in range(1, 8)], 3) if len(rref(list(p))) == 3]
    out = set()
    base0 = P1 + [x << 6 for x in P2]
    for fb in bases:
        G = [e[i] | (fb[i] << 6) for i in range(3)]
        Kb = rref(base0 + G)
        if len(Kb) == 6: out.add(tuple(sorted(Kb)))
        elif len(Kb) == 5:
            for w in range(1, 1 << 12):
                K = rref(Kb + [w])
                if len(K) == 6: out.add(tuple(sorted(K)))
    S = TB[n1] | {m << 6 for m in TB[n2]}
    good = []
    r488.N = 12
    for K in out:
        K = list(K)
        low = [v for v in range(1, 64) if len(rref(K + [v])) == 6]
        high = [v for v in range(1, 64) if len(rref(K + [v << 6])) == 6]
        if sorted(rref(low)) == sorted(rref(P1)) and sorted(rref(high)) == sorted(rref(P2)) and is_killer(S, K)[0]: good.append(K)
    r488.N = 6
    return good
if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'reps':
        res = {}
        for name in ('A', 'B'):
            for p, need in ((1, 1), (2, 1)):
                Ps = deficient(name, p, need); R = orbit_reps(name, Ps) if Ps else []
                res[f'{name}{p}'] = R; print(name, 'dim', p, 'deficiency >=', need, ':', len(Ps), 'subspaces,', len(R), 'orbit reps', flush=True)
        json.dump(res, open('r508_reps.json', 'w'))
    if mode == 'run':
        n1, n2, k1, k2, budget = sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5], int(float(sys.argv[6]))
        R = json.load(open('r508_reps.json'))
        for P1 in R[k1]:
            for P2 in R[k2]:
                t0 = time.time(); Ks = killers(n1, n2, P1, P2)
                S = TB[n1] | {m << 6 for m in TB[n2]}
                st = dict(K=len(Ks), fo=0, so=0, sat_calls=0, unsat=0, unk=0, sat=0)
                for K in Ks:
                    Sy, sols, full = fo_solutions(S, K)
                    if not full: st['fo'] += 1; continue
                    sp = [x for x in full if so_test(Sy, x)]
                    if not sp: st['so'] += 1; continue
                    for x in sp:
                        r = fixed3(Sy, x, budget); st['sat_calls'] += 1
                        st[{'UNSAT': 'unsat', 'UNK': 'unk', 'SAT': 'sat'}[r]] += 1
                        if r == 'SAT': print('SAT FOUND', K, x, flush=True); break
                print(f'{n1}+{n2} P1={P1} P2={P2}: {st} ({time.time()-t0:.0f}s)', flush=True)
