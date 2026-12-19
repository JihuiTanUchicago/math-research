# Auditor script (run 298, pass 2 of rows 26c-6a, 26c-6b). Input: the file of the 144 exceptional d = 4 supports
# (audit_lemma_k_acyclic_gadget.py census 4 2 exc4.txt). (1) isomorphism classes under permutations of the values of
# each coordinate, with and without the swap of coordinates 2 and 3. (2) field-independent necessary condition for
# Q >= 3 (consequence (a) of LEMMA_K_ACYCLIC with rank <= term rank, in each of the three directions): for every
# direction x and every set S of x-values, the cells with x-value outside S must have a matching of size >= 3 - |S|
# in the bipartite graph of the other two coordinates.   python3 audit_lemma_k_pass2_classes.py exc4.txt
import sys, itertools
sys.dont_write_bytecode = True
def matching(edges):
    adj = {}
    for l, r in edges: adj.setdefault(l, []).append(r)
    mt = {}
    def aug(l, seen):
        for r in adj[l]:
            if r in seen: continue
            seen.add(r)
            if r not in mt or aug(mt[r], seen): mt[r] = l; return True
        return False
    return sum(aug(l, set()) for l in adj)
def refuted(Z, r=3):
    for x in range(3):
        vals = sorted(set(c[x] for c in Z)); o = [i for i in range(3) if i != x]
        for k in range(len(vals) + 1):
            for S in itertools.combinations(vals, k):
                if matching(set((c[o[0]], c[o[1]]) for c in Z if c[x] not in S)) < r - k: return (x, S)
    return None
def canon(Z, swap):
    best = None
    forms = [Z] + ([[(a, c, b) for a, b, c in Z]] if swap else [])
    for W in forms:
        nb = max(c[1] for c in W) + 1; nc = max(c[2] for c in W) + 1
        for pa in itertools.permutations(range(4)):
            for pb in itertools.permutations(range(nb)):
                W2 = [(pa[a], pb[b], c) for a, b, c in W]
                for pc in itertools.permutations(range(nc)):
                    t = tuple(sorted((a, b, pc[c]) for a, b, c in W2))
                    if best is None or t < best: best = t
    return best
sup = []
for line in open(sys.argv[1]):
    v = list(map(int, line.split())); n = v[0]
    sup.append([tuple(v[2 + 3 * i: 5 + 3 * i]) for i in range(n)])
ref = sum(refuted(Z) is not None for Z in sup)
print('supports:', len(sup), ' refuted by the term-rank (Hall) condition in some direction:', ref)
for swap in (False, True):
    cl = {}
    for Z in sup: cl.setdefault(canon(Z, swap), []).append(Z)
    print('classes', 'with' if swap else 'without', 'swap of coordinates 2, 3:', len(cl))
    for k in sorted(cl): print('  ', len(cl[k]), list(k), 'dims', [len(set(c[i] for c in k)) for i in range(3)])
