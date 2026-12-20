#!/usr/bin/env python3
"""Auditor script, run 308 (2026-12-20), pass 2 of proofs/CHARP_TERM_RANK_CLAUDE.md.  Standard library only.
Usage: python3 audit_r229_pass2.py QFULL [mode]     (QFULL = compiled audits/scripts/audit_subrank_full_third.c)
Modes:
  mono   auditor lemma M (audit file): for a 3-tensor and q >= 3, Q >= q forces q support cells pairwise distinct in
         two coordinates and NOT all equal in the remaining one, over every field.  Random supports in which every
         such q-set is monochromatic (and at least one exists): Q >= q must be false over F2, F3, F5, F7.
  z3     integer tensor = structure tensor of Z[x]/(x^3 - 1) in the basis 1, u, u^2 (u = x - 1): Q = 3 mod 7 and
         mod 13, Q < 3 mod 3, and nu^(3)_f of the mod-3 support (a discriminating instance for R229 at p = 3)
  q2     control: q = 2 is a true exception to lemma M (the even cube over F3)
"""
import sys, itertools, random, subprocess
sys.dont_write_bytecode = True

def qfull(exe, p, tens, dims, q, timeout=None):
    n1, n2, n3 = dims; assert n3 == q
    lines = ["%d %d %d %d %d" % (p, n1, n2, q, len(tens))]
    for cells in tens:
        T = [0] * (n1 * n2 * q)
        for (a, b, c), co in cells.items(): T[(a * n2 + b) * q + c] = co % p
        lines.append(" ".join(map(str, T)))
    out = subprocess.run([exe], input="\n".join(lines) + "\n", capture_output=True, text=True, timeout=timeout).stdout.split()
    return [int(x) for x in out]

def transversals(cells, f, q):
    """q-sets of cells pairwise distinct in the two coordinates other than f; yields the multiset of f-values"""
    o = [g for g in range(3) if g != f]
    for S in itertools.combinations(cells, q):
        if all(len({c[g] for c in S}) == q for g in o):
            yield tuple(sorted(c[f] for c in S))

def mode_mono(exe):
    rng = random.Random(308)
    # run 308 executed exactly this configuration; a larger one (F7, f = 2, 3, q = 4) did not finish in the time box
    for dims, q, f, primes, nsup in (((4, 4, 3), 3, 0, (2, 3, 5), 200),):
        allc = list(itertools.product(*[range(n) for n in dims]))
        sup = []; tries = 0
        while len(sup) < nsup:
            tries += 1
            # f-slices: a few carry dense blocks, the others a few cells
            cells = set()
            for v in range(dims[f]):
                dens = rng.choice((0.15, 0.3, 0.7))
                for c in allc:
                    if c[f] == v and rng.random() < dens: cells.add(c)
            cells = sorted(cells)
            if len(cells) > 22: continue
            tv = set(transversals(cells, f, q))
            if tv and all(len(set(t)) == 1 for t in tv) and len({c[f] for c in cells}) >= q:
                sup.append((cells, len({t[0] for t in tv})))
        ncol = [k for _, k in sup]
        print('format %s, q = %d, f = %d: %d supports (of %d tried) with a q-transversal in the other two coordinates, '
              'all of them monochromatic in f; colours carrying one: %s'
              % (dims, q, f + 1, len(sup), tries, {k: ncol.count(k) for k in sorted(set(ncol))}))
        for p in primes:
            tens = [{c: rng.randrange(1, p) for c in cells} for cells, _ in sup for _ in range(3)]
            res = qfull(exe, p, tens, dims, q)
            print('   F%d: %d tensors, Q >= %d for %d' % (p, len(tens), q, sum(res)))

def z3_tensor():
    # u^a u^b in the basis 1, u, u^2 of Z[u]/(u^3 + 3u^2 + 3u)
    def mul(x, y):
        r = [0] * 5
        for i in range(3):
            for j in range(3): r[i + j] += x[i] * y[j]
        for k in (4, 3):
            c = r[k]; r[k] = 0; r[k - 1] -= 3 * c; r[k - 2] -= 3 * c
        return r[:3]
    e = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
    return {(a, b, c): mul(e[a], e[b])[c] for a in range(3) for b in range(3) for c in range(3) if mul(e[a], e[b])[c]}

def mode_z3(exe):
    T = z3_tensor()
    print('integer tensor:', sorted(T.items()))
    for p in (2, 3, 5, 7, 13):
        Tp = {c: v % p for c, v in T.items() if v % p}
        cells = sorted(Tp)
        r = qfull(exe, p, [Tp], (3, 3, 3), 3)[0]
        nus = []
        for f in range(3):
            tv = set(transversals(cells, f, 3))
            nus.append(3 if any(max(t.count(x) for x in t) <= p - 1 for t in tv) else '<3')
        free = [3 if any(True for _ in transversals(cells, f, 3)) else '<3' for f in range(3)]
        print('   mod %2d: %2d cells, Q >= 3: %d, nu^(p)_f (f = 1, 2, 3): %s, one-free-factor bound: %s'
              % (p, len(cells), r, nus, free))

def mode_q2(exe):
    T = {(a, b, (a + b) % 2): 1 for a in range(2) for b in range(2)}
    tv = set(transversals(sorted(T), 2, 2))
    print('even cube, f = 3: 2-transversals in coordinates 1, 2 have third values', sorted(tv))
    for p in (2, 3, 5):
        print('   F%d: Q >= 2: %d' % (p, qfull(exe, p, [T], (2, 2, 2), 2)[0]))

if __name__ == '__main__':
    exe = sys.argv[1]; mode = sys.argv[2] if len(sys.argv) > 2 else 'all'
    if mode in ('z3', 'all'): mode_z3(exe)
    if mode in ('q2', 'all'): mode_q2(exe)
    if mode in ('mono', 'all'): mode_mono(exe)
