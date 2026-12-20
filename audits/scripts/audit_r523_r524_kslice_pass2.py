#!/usr/bin/env python3
"""Audit pass 2 of proofs/SLICE_STRENGTH_FQ_CLAUDE.md lines 1 to 140 (R092, R093, round 524).

New in this pass (pass 1 tested Lemma 9 / Lemma 10 / mirror k = 2 / padded Lemma 10 only):
  A. the copy construction of R093 (k >= 2 copies, sets of size r >= 2, extra variable Q + 1 - i),
  B. the block padding of round 524 (d > k r + 1),
  C. the mirror construction of round 524 with k = 3 (d = 6) and k = 2,
each on random instances, with
  * the Gale antichain property (sorted index sequences, componentwise),
  * hs(supp f) = hs of the instance, by brute force,
  * hs_k(supp f) = hs of the instance, by brute force over families of k-subsets of variables
    (the file proves only <=; >= follows from the chain, tested here directly),
  * S_{d-1,1}(f) >= hs: NO subspace L of linear forms of dimension hs - 1 has f in the ideal (L)
    (exhaustive over all subspaces, by reduced echelon forms; f in (L) iff the substitution phi_L kills f),
  * control: the coordinate subspace of a minimum hitting set does kill f (so S_{d-1,1} = hs exactly),
  * control: with ONE shared padding variable the support is not an antichain-free case: S_{d-1,1} = 1.
Not computed: S_{d-k,1^k} itself for k >= 2 (it is squeezed between the two ends).
Python 3 standard library only.  usage: audit_r523_r524_kslice_pass2.py [seed]
"""
import sys, random, itertools

def gale_le(a, b):
    return len(a) == len(b) and all(x <= y for x, y in zip(sorted(a), sorted(b)))

def antichain(mons):
    return not any(i != j and gale_le(a, b) for i, a in enumerate(mons) for j, b in enumerate(mons))

def hs(sets, universe):
    for s in range(0, len(universe) + 1):
        for H in itertools.combinations(universe, s):
            Hs = set(H)
            if all(Hs & set(S) for S in sets):
                return s, H

def hs_k(sets, universe, k, bound):
    """least number of k-subsets of the universe such that every set contains one of them (search up to bound)."""
    ksets = [frozenset(c) for c in itertools.combinations(universe, k)]
    ksets = [c for c in ksets if any(c <= set(S) for S in sets)]   # useless k-sets can be dropped
    for s in range(0, bound + 1):
        for fam in itertools.combinations(ksets, s):
            if all(any(c <= set(S) for c in fam) for S in sets):
                return s
    return None

def subspaces(V, s, p):
    """all s-dimensional subspaces of F_p^V as reduced echelon bases: (pivots, rows) with pivot = least index."""
    for piv in itertools.combinations(range(V), s):
        pset = set(piv)
        free = [[r for r in range(pj + 1, V) if r not in pset] for pj in piv]
        for coefs in itertools.product(*[itertools.product(range(p), repeat=len(fr)) for fr in free]):
            yield piv, [dict((r, c) for r, c in zip(fr, cf) if c) for fr, cf in zip(free, coefs)]

def phi(f, piv, rows, p):
    """substitution X_{p_j} -> - sum c_{jr} X_r applied to f = {sorted index tuple: coefficient}."""
    sub = {pj: [(r, (-c) % p) for r, c in row.items()] for pj, row in zip(piv, rows)}
    out = {}
    for mon, c in f.items():
        for choice in itertools.product(*[sub.get(i, [(i, 1)]) for i in mon]):
            cc = c
            for _, e in choice:
                cc = cc * e % p
            if cc:
                key = tuple(sorted(i for i, _ in choice))
                out[key] = (out.get(key, 0) + cc) % p
    return {m: c for m, c in out.items() if c}

def S_at_least(f, V, s, p):
    """True iff no subspace of dimension s - 1 contains f in its ideal; returns (flag, number of subspaces)."""
    cnt = 0
    for piv, rows in subspaces(V, s - 1, p):
        cnt += 1
        if not phi(f, piv, rows, p):
            return False, cnt
    return True, cnt

def copy_construction(n, sets, k, pad):
    """R093 (pad = 0: one extra variable Q + 1 - i) and round 524 (pad = p >= 1 fresh private variables,
    block of larger i lower).  0-based.  pad = 0 is the case p = 1 of the block padding."""
    m = len(sets); pp = max(pad, 1); B = k * n
    mons = []
    for i, S in enumerate(sets):
        mon = [t * n + j for t in range(k) for j in S] + [B + pp * (m - 1 - i) + j for j in range(pp)]
        mons.append(tuple(sorted(mon)))
    return mons, B + pp * m

def mirror(n, edges, k):
    mons = []
    for (u, v) in edges:
        mon = []
        for t in range(k):
            mon += [t * n + u, t * n + v] if t % 2 == 0 else [t * n + (n - 1 - u), t * n + (n - 1 - v)]
        mons.append(tuple(sorted(mon)))
    return mons, k * n

def run_case(name, mons, V, base_sets, base_universe, k, p, rng, stats):
    assert len(set(mons)) == len(mons) and all(len(set(mo)) == len(mo) for mo in mons)
    if not antichain(mons):
        stats['bad'].append((name, 'not an antichain', mons)); return
    h0, _ = hs(base_sets, base_universe)
    h1, H = hs(mons, range(V))
    hk = hs_k(mons, range(V), k, h0)
    if not (h0 == h1 == hk):
        stats['bad'].append((name, 'hs values', h0, h1, hk, mons)); return
    f = {mo: (1 if p == 2 else rng.randrange(1, p)) for mo in mons}
    flag, cnt = S_at_least(f, V, h0, p)
    stats['subspaces'] += cnt
    if not flag:
        stats['bad'].append((name, 'f lies in the ideal of a subspace of dimension hs - 1', mons)); return
    # control: coordinate subspace of a minimum hitting set kills f
    if phi(f, tuple(sorted(H)), [dict() for _ in H], p):
        stats['bad'].append((name, 'coordinate subspace of a hitting set does not kill f', mons)); return
    stats['ok'] += 1
    stats['byname'][name] = stats['byname'].get(name, 0) + 1

def main():
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    rng = random.Random(seed)
    stats = {'ok': 0, 'bad': [], 'subspaces': 0, 'byname': {}}
    def limit(V, h, p):       # keep the number of subspaces of dimension h - 1 manageable
        if p == 3 and V > 8: return False
        if h - 1 <= 1: return True
        if h - 1 == 2: return p == 2 and V <= 9
        return False
    # A, B: copy construction with and without block padding
    for trial in range(150):
        n = rng.choice([3, 4]); r = rng.choice([2, 3]) if n == 4 else 2
        k = rng.choice([2, 3]); m = rng.randint(2, 4)
        allsets = list(itertools.combinations(range(n), r))
        if m > len(allsets): continue
        sets = sorted(rng.sample(allsets, m))          # lexicographic order
        pad = rng.choice([0, 0, 2, 3])
        mons, V = copy_construction(n, sets, k, pad)
        h0, _ = hs(sets, range(n))
        for p in (2, 3):
            if V <= 13 and limit(V, h0, p):
                run_case('copy k=%d r=%d pad=%d F_%d' % (k, r, pad, p), mons, V, sets, range(n), k, p, rng, stats)
    # C: mirror construction, k = 2, 3, all graphs on 3 vertices and random graphs on 4 vertices
    for n in (3, 4):
        alle = list(itertools.combinations(range(n), 2))
        for mask in range(1, 1 << len(alle)):
            edges = [e for i, e in enumerate(alle) if mask >> i & 1]
            h0, _ = hs(edges, range(n))
            for k in (2, 3):
                mons, V = mirror(n, edges, k)
                for p in (2, 3):
                    if limit(V, h0, p):
                        run_case('mirror k=%d n=%d F_%d' % (k, n, p), mons, V, edges, range(n), k, p, rng, stats)
    # control 1: wrong listing order (reverse lexicographic) must sometimes destroy the antichain property
    broken = 0
    for trial in range(300):
        n = 4; sets = sorted(rng.sample(list(itertools.combinations(range(n), 2)), 3), reverse=True)
        mons, V = copy_construction(n, sets, 2, 0)
        if not antichain(mons): broken += 1
    # control 2: shared padding variable: S_{d-1,1} = 1 although hs of the instance can be 2
    n = 4; edges = [(0, 1), (2, 3)]
    mons, V = mirror(n, edges, 2)
    shared = {tuple(sorted(mo + (V,))): 1 for mo in mons}
    killed = not phi(shared, (V,), [dict()], 2)
    print('cases passed:', stats['ok'], ' failures:', len(stats['bad']), ' subspaces enumerated:', stats['subspaces'])
    for kname in sorted(stats['byname']): print('  ', kname, stats['byname'][kname])
    for b in stats['bad'][:5]: print('  FAILURE', b)
    print('control 1 (sets listed in reverse order): antichain property fails in', broken, 'of 300')
    print('control 2 (one shared padding variable, hs of the graph = 2): f in ideal of one variable:', killed)

main()
