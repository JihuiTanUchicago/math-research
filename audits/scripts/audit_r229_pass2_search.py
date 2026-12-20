#!/usr/bin/env python3
"""Auditor script, run 308 (2026-12-20). Random search (50 s) for coloured bipartite supports in which every
3-matching is monochromatic and at least two colours carry one (Lemma M of audits/AUDIT_CHARP_TERM_RANK_CLAUDE.md)."""
import itertools, random, sys, time
rng = random.Random(1)
def search(nb, nc, ncol, q, tlim):
    grid = list(itertools.product(range(nb), range(nc)))
    # all q-matchings of the grid
    matchings = [m for m in itertools.combinations(grid, q) if len({e[0] for e in m}) == q and len({e[1] for e in m}) == q]
    found = {}; t0 = time.time(); tries = 0
    while time.time() - t0 < tlim:
        tries += 1
        col = {}
        k = rng.randint(4, 12)
        for e in rng.sample(grid, k):
            col[e] = rng.sample(range(ncol), 1 if rng.random() < 0.8 else 2)
        ok = True; carry = set()
        for m in matchings:
            if all(e in col for e in m):
                cs = [col[e] for e in m]
                if any(len(c) > 1 for c in cs) or len({c[0] for c in cs}) > 1: ok = False; break
                carry.add(cs[0][0])
        if ok and len(carry) >= 2:
            used = {c for v in col.values() for c in v}
            key = (len(carry), len(used))
            if key not in found: found[key] = col; print(nb, nc, ncol, q, key, sorted(col.items()), flush=True)
    print('tries', tries, 'keys', sorted(found))
search(4, 4, 3, 3, 25)
search(5, 5, 3, 3, 25)
