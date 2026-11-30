"""Parity of hypergraph perfect matchings through a hidden isotropic subspace (F2).

solve(Omega, Q, N, kmax) -> (Z, U, how)
  Omega : set of 2-bit masks (graph edges),  Q : set of 4-bit masks (quartic hyperedges)
  Z     : parity of the number of partitions of {0..N-1} into edges of Omega and Q
  U     : the cover used (list of bitmask vectors), how : 'kernel', 'blocks' or 'exact'
Returns None if no cover of dimension <= kmax is found (then use brute()).
See PAPER.md for the statements; every routine here verifies the cover before using it.
"""
import random
from dc import Search, in_filtration, rank_basis, transform, pc
from r13 import recover2
from r28 import recover_eval
from r11 import evaluate_fast
from r20 import evaluate_batch
from r23 import cover_combined as cover_by_blocks

def find_cover(Q, N, kmax, seed=0, budget=4000, exact_limit=26):
    rng = random.Random(seed)
    # smallest budget first: recover2 accepts any verified cover within its budget, and a
    # generous budget can return a valid but non-minimal cover (found in round 23)
    for kk in range(1, kmax + 1):
        U, rank, _ = recover2(Q, N, kk, rng, budget=max(300, budget // kmax))
        if U is not None:
            return U, 'kernel'
    U, _, _ = recover_eval(Q, N, kmax, rng, budget=1500)
    if U is not None:
        return U, 'evaluation'
    Ub, info = cover_by_blocks(Q, N, rng)
    if Ub is not None and len(Ub) <= kmax:
        return Ub, 'blocks'
    if N <= exact_limit:
        for k in range(kmax + 1):
            U = Search(Q, N, k).run()
            if U is not None:
                return U, 'exact'
    return None, None

def certified_minimal(Q, N, U):
    """True if the flattening bound proves no cover of dimension len(U)-1 exists:
    rank(M_Q) > (k-1)(N-1).  (Sufficient, not necessary.)"""
    from r12b import flattening
    _, _, rank = flattening(Q, N)
    return rank > (len(U) - 1) * (N - 1)

def solve(Omega, Q, N, kmax, seed=0):
    U, how = find_cover(Q, N, kmax, seed)
    if U is None:
        return None
    assert in_filtration(Q, U, N)
    z = evaluate_batch([Omega, Q], N, U)
    return z, U, how

def solve_strength(Omega, Q, N, smax=3, seed=0):
    """Fallback when no small cover is found: recover a strength decomposition (generic case, needs N >= 4s + 6)
    and evaluate with 4^s Pfaffians.  Returns (Z, (As, Bs)) or None."""
    from r35 import decompose3
    from r30 import eval_strength
    rng = random.Random(seed)
    for s in range(1, smax + 1):
        if N < 4 * s + 6: break
        dec, _ = decompose3(Q, N, s, rng)
        if dec is not None:
            return eval_strength(Omega, dec[0], dec[1], N), dec
    return None

def solve_any(Omega, Q, N, seed=0, kmax=5):
    """Try the three structures in order of cost.  Returns (Z, description) or None.
    Every structure is verified before it is used."""
    from r35 import decompose3
    from r30 import eval_strength
    from r36 import recognize_mixed
    from r34 import eval_mixed_strength
    rng = random.Random(seed)
    U, how = find_cover(Q, N, kmax, seed, exact_limit=0)
    if U is not None:
        return evaluate_batch([Omega, Q], N, U), "cover of dimension %d (%s)" % (len(U), how)
    from r39b import decompose_lowrank
    plan = [('s', 1), ('s', 2), ('l', 2), ('m', 3, 1), ('m', 4, 1), ('m', 3, 2), ('s', 3), ('l', 3)]
    for step in plan:
        if step[0] == 'l':
            s = step[1]
            if N < 4 * s + 6: continue
            dec, msg = decompose_lowrank(Q, N, s, rng)
            if dec is not None:
                return eval_strength(Omega, dec[0], dec[1], N), "strength %d with a low-rank factor" % s
        elif step[0] == 's':
            s = step[1]
            if N < 4 * s + 6: continue
            dec, _ = decompose3(Q, N, s, rng)
            if dec is not None:
                return eval_strength(Omega, dec[0], dec[1], N), "strength %d" % s
        else:
            k, s = step[1], step[2]
            if N - k < 4 * s + 6: continue
            res, msg = recognize_mixed(Q, N, k, s, rng, attempts=2)
            if res is not None:
                Uc, Qcov, As, Bs = res
                return eval_mixed_strength(Omega, Qcov, As, Bs, N, Uc), "mixed: cover %d + %d product(s)" % (k, s)
    return None

def brute(Omega, Q, N):
    monos = list(Omega) + list(Q)
    by = [[] for _ in range(N)]
    for m in monos:
        by[(m & -m).bit_length() - 1].append(m)
    full = (1 << N) - 1
    memo = {full: 1}
    def f(mask):
        if mask in memo:
            return memo[mask]
        v = (~mask & full); v = (v & -v).bit_length() - 1
        r = 0
        for m in by[v]:
            if m & mask == 0:
                r ^= f(mask | m)
        memo[mask] = r
        return r
    return f(0)

if __name__ == "__main__":
    import itertools, time
    rng = random.Random(2026)
    ok = tot = 0; hows = {}
    for _ in range(40):
        N = rng.choice([10, 12, 14]); k = rng.choice([2, 3, 4])
        ms = [sum(1 << i for i in c) for c in itertools.combinations(range(N), 4)]
        Qp = {m for m in ms if pc(m & ((1 << k) - 1)) >= 2 and rng.random() < rng.choice([0.1, 0.5])}
        if not Qp: continue
        while True:
            M = [rng.randrange(1, 1 << N) for _ in range(N)]
            if len(rank_basis(M)) == N: break
        H = transform(Qp, M)
        Om = {(1 << i) | (1 << j) for i in range(N) for j in range(i) if rng.random() < 0.5}
        r = solve(Om, H, N, k)
        tot += 1
        if r is None: hows['none'] = hows.get('none', 0) + 1; continue
        z, U, how = r; hows[how] = hows.get(how, 0) + 1
        ok += (z == brute(Om, H, N))
    print("self-test: solve == brute in", ok, "/", tot, "methods used:", hows)
