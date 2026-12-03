# Round 775: pattern-level "ratio transfer + rank-one neighbour" rule (circuit propagation), sound, no algebra.
import pickle, sys, itertools
def rule(H, q, circ, pat, sdr, others, r, verbose=False):
    supp = lambda kind, v: frozenset(i for i in range(r) if pat.get((kind, v, i), 0))
    par = set()   # forced parallel pairs (kind, v, w)
    qc = [x for x in H if x[0] == q]
    diag_lists = [[x for x in H if x[0] == p] + qc for p in circ] + [[x for x in H if x[0] == g] for g in others]
    for terms in diag_lists:
        for side in ('c', 'b'):          # side = vectors whose ratio is transferred; other side gives coordinate i
            oth = 'b' if side == 'c' else 'c'
            gv = (lambda x: x[2]) if side == 'c' else (lambda x: x[1])
            ov = (lambda x: x[1]) if side == 'c' else (lambda x: x[2])
            for j, jj in itertools.combinations(range(r), 2):
                for i in range(r):
                    if i in (j, jj): continue
                    hit = [x for x in terms if i in supp(oth, ov(x)) and (supp(side, gv(x)) & {j, jj})]
                    if len(hit) != 2: continue
                    y, z = gv(hit[0]), gv(hit[1])
                    if y == z: continue
                    if supp(side, y) | supp(side, z) <= {j, jj} and supp(side, y) and supp(side, z):
                        par.add((side, min(y, z), max(y, z)))
                        if verbose: print('parallel', side, y, z, 'cols', j, jj, 'via coord', i, 'terms', hit)
    for g, k in others.items():
        cells = [x for x in H if x[0] == g]
        if len(cells) != 2: continue
        for side, idx in (('c', 2), ('b', 1)):
            y, z = cells[0][idx], cells[1][idx]
            if (side, min(y, z), max(y, z)) in par:
                # M_g rank <= 1 and diagonal with nonzero (k,k): the shared direction must be e_k
                if supp(side, y) != {k} or supp(side, z) != {k}:
                    if verbose: print('contradiction: group', g, 'rank one via', side, y, z, 'SDR', k)
                    return True
    return False
if __name__ == '__main__':
    H, q, circ, pat, sdr, r = pickle.load(open(sys.argv[1], 'rb'))
    others = {g: None for g in set(x[0] for x in H) if g != q and g not in circ}
    # SDR of the remaining group: the index not used by the circuit SDR or q's
    for g in others:
        used = set(sdr.values())
        others[g] = [i for i in range(r) if i not in used][0]
    print(sys.argv[1], 'others', others, 'rule fires:', rule(H, q, circ, pat, sdr, others, r, verbose=True))
