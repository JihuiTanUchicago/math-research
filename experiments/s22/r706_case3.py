# Round 706: case-split Groebner test of fullness (characteristic 0). Full <=> every a-group matrix
# M_p = sum_{x in G_p} b_x c_x^T is diagonal, diag(M_p) = delta_p, and det(delta) != 0. Case = (S_p)_p with
# S_p = supp(delta_p), 1 <= |S_p| <= 2 (two cells per group). Sound covering: every full solution lies in the case
# S_p = supp(delta_p). In a case: delta_p[k] = 0 for k not in S_p; if |S_p| = 2 the rank of M_p is 2, so all four
# vectors of the group lie in span{e_i : i in S_p} (zero the other coordinates) and are nonzero.
# Rank-1 groups (|S_p| = {i}) split further: the two b-vectors are dependent, hence both multiples of e_i, or the
# two c-vectors are dependent, hence both multiples of e_i (rank M = rank of the other pair; row/column space = <e_i>).
# Pruning: (delta_p) needs a system of distinct representatives of the S_p; a nonzero vector shared by two
# rank-2 groups needs S_p and S_q to meet; cases are taken up to permutations of the output indices.
# Output: per instance, number of cases and whether all case ideals have Groebner basis [1].
import sys, ast, itertools, time
import sympy as sp, os
MODP = int(os.environ.get('MODP', '0'))
def sdr(Ss):
    d = len(Ss)
    return any(all(perm[p] in Ss[p] for p in range(d)) for perm in itertools.permutations(range(d)))
def run(H, verbose=False):
    d = 1 + max(x[0] for x in H); d2 = 1 + max(x[1] for x in H); d3 = 1 + max(x[2] for x in H)
    G = [[x for x in H if x[0] == p] for p in range(d)]
    opts = [(frozenset([i]), f) for i in range(d) for f in 'bc'] + [(frozenset(s), '') for s in itertools.combinations(range(d), 2)]
    seen = set(); cases = []
    for O in itertools.product(opts, repeat=d):
        Ss = [o[0] for o in O]; Fs = [o[1] for o in O]
        if not sdr(Ss): continue
        key = min(tuple((tuple(sorted(pi[i] for i in S)), f) for S, f in O) for pi in itertools.permutations(range(d)))
        if key in seen: continue
        seen.add(key)
        # shared values between rank-2 groups must have meeting supports
        ok = True
        for f in (1, 2):
            for x, y in itertools.combinations(H, 2):
                if x[f] == y[f] and len(Ss[x[0]]) == 2 and len(Ss[y[0]]) == 2 and not (Ss[x[0]] & Ss[y[0]]): ok = False
        if ok: cases.append((Ss, Fs))
    Bs = [[sp.Symbol(f'b{i}_{v}') for v in range(d2)] for i in range(d)]
    Cs = [[sp.Symbol(f'c{i}_{v}') for v in range(d3)] for i in range(d)]
    t = sp.Symbol('t'); allone = True; t0 = time.time()
    for ci, (Ss, Fs) in enumerate(cases):
        zero = set()
        for p in range(d):
            if Fs[p]:
                for x in G[p]:
                    for i in range(d):
                        if i not in Ss[p]: zero.add(Bs[i][x[1]] if Fs[p] == 'b' else Cs[i][x[2]])
            if len(Ss[p]) == 2:
                for x in G[p]:
                    for i in range(d):
                        if i not in Ss[p]: zero.add(Bs[i][x[1]]); zero.add(Cs[i][x[2]])
        sub = {z: 0 for z in zero}
        B = sp.Matrix(d, d2, lambda i, v: Bs[i][v].subs(sub)); C = sp.Matrix(d, d3, lambda i, v: Cs[i][v].subs(sub))
        eqs = []; D = []
        for p in range(d):
            M = sp.zeros(d, d)
            for x in G[p]: M += B[:, x[1]] * C[:, x[2]].T
            eqs += [sp.expand(M[j, k]) for j in range(d) for k in range(d) if j != k]
            eqs += [sp.expand(M[k, k]) for k in range(d) if k not in Ss[p]]
            D.append([M[j, j] for j in range(d)])
        eqs.append(sp.expand(t * sp.Matrix(D).det() - 1))
        eqs = [e for e in eqs if e != 0]
        if any(e.is_number for e in eqs): continue          # e.g. -1 = 0: case impossible
        gens = sorted(set().union(*[e.free_symbols for e in eqs]), key=str)
        Gb = sp.groebner(eqs, *gens, order='grevlex', **({'modulus': MODP} if MODP else {}))
        one = list(Gb.exprs) == [1]
        if verbose: print('  case', ci, [sorted(S) for S in Ss], one, '%.1f' % (time.time() - t0), flush=True)
        if not one: allone = False; return len(cases), False, [(sorted(S), f) for S, f in zip(Ss, Fs)]
    return len(cases), allone, None
if __name__ == '__main__':
    src, a, b = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    L = [ast.literal_eval(l) for l in open(src).read().splitlines() if l.startswith('[')]
    for i in range(a, min(b, len(L))):
        t0 = time.time(); n, ok, bad = run(L[i])
        print(i, 'cases', n, 'all [1]:', ok, bad, 'time %.1f' % (time.time() - t0), flush=True)
