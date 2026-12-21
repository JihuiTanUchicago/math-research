# Audit run 346 (pass 2 of row 26c-5v): rounds 816 to 855 of proofs/STATUS_ROUTE_B_CLAUDE.md.
# Independent F_2 tests of the two open statements recorded in these rounds, with the exact subrank decision
# program audits/scripts/audit_subrank_decide.c (written from the definition, no SAT solver, no author code):
#   T1  mixed Lemma F (OPEN_PROBLEMS, round 825): Z with every value in at most two cells and no two cells agreeing
#       in two coordinates; if Q_F2(T_Z) = s(Z) (slice cover number) then nu_ind(Z) = s(Z).  Tested WITHOUT the
#       exact tightness filter (a larger class than the author's), s(Z) <= 3.
#   T2  W_1 (OPEN_PROBLEMS, round 821): T = T_1 + .. + T_q, each part inside one slice, Q(T) = q - 1  =>  some part
#       can be removed keeping the subrank.  Tested on arbitrary F_2 parts (not only 0/1 supports with values in at
#       most two cells), q = 2, 3, 4.
#   T3  the sentence of round 829 / F108: Q_F2(X) = 2, Q_F2(X') = 3 (the author used a SAT program).
# Usage: gcc -O2 -o /tmp/dec audits/scripts/audit_subrank_decide.c
#        python3 audits/scripts/audit_routeB_r816_855_pass2.py /tmp/dec [seed]
#        optional further arguments: trials of T1, trials of T2, which tests ('123')
# Standard library only. Negative answers of the decider at r = 3 are slow: run with a timeout.
import itertools, random, subprocess, sys

DEC = sys.argv[1]
seed = int(sys.argv[2]) if len(sys.argv) > 2 else 346
N1 = int(sys.argv[3]) if len(sys.argv) > 3 else 6000      # trials of T1
N2 = int(sys.argv[4]) if len(sys.argv) > 4 else 400       # trials of T2
WHICH = sys.argv[5] if len(sys.argv) > 5 else '123'
rnd = random.Random(seed)

def decide(batch):
    """batch: list of (dims, r, set of cells); returns list of 0/1 (Q >= r over F_2)."""
    if not batch: return []
    lines = []
    for (n1, n2, n3), r, cells in batch:
        ent = ['1' if (i, j, k) in cells else '0' for i in range(n1) for j in range(n2) for k in range(n3)]
        lines.append('2 %d %d %d %d %s' % (n1, n2, n3, r, ' '.join(ent)))
    out = subprocess.run([DEC], input='\n'.join(lines) + '\n', capture_output=True, text=True).stdout.split()
    assert len(out) == len(batch)
    return [int(x) for x in out]

def compact(cells):
    maps = [{v: t for t, v in enumerate(sorted({c[f] for c in cells}))} for f in range(3)]
    return frozenset(tuple(maps[f][c[f]] for f in range(3)) for c in cells), tuple(len(m) for m in maps)

def is_ind(M, Z):
    for f in range(3):
        if len({c[f] for c in M}) < len(M): return False
    I = [{c[f] for c in M} for f in range(3)]
    Ms = set(M)
    return not any(c not in Ms and all(c[f] in I[f] for f in range(3)) for c in Z)

def nu_ind(Z):
    Z = sorted(Z)
    for m in range(len(Z), 0, -1):
        if any(is_ind(M, Z) for M in itertools.combinations(Z, m)): return m
    return 0

def cover(Z):
    sl = sorted({(f, c[f]) for c in Z for f in range(3)})
    for m in range(1, len(sl) + 1):
        for S in itertools.combinations(sl, m):
            if all(any((f, c[f]) in S for f in range(3)) for c in Z): return m

# ---------- T1 ----------
def t1():
    seen = set(); cases = []
    for trial in range(N1):
        n = rnd.choice((3, 4, 4, 5, 5, 5, 6, 6, 6))
        d = rnd.choice((3, 4, 4, 5))    # more values than 4 in a leg are rejected below (decider time)
        Z = set(); cnt = [dict(), dict(), dict()]
        for _ in range(40):
            if len(Z) == n: break
            c = tuple(rnd.randrange(d) for _ in range(3))
            if c in Z or any(cnt[f].get(c[f], 0) >= 2 for f in range(3)): continue
            if any(sum(c[f] == e[f] for f in range(3)) >= 2 for e in Z): continue
            Z.add(c)
            for f in range(3): cnt[f][c[f]] = cnt[f].get(c[f], 0) + 1
        if len(Z) != n: continue
        Zc, dims = compact(Z)
        if max(dims) > 4 or Zc in seen: continue
        seen.add(Zc)
        s = cover(Zc)
        if s > 3: continue
        if max(dims) == 5 and sum(x == 5 for x in dims) > 1 and rnd.random() < 0.9: continue   # slow for the decider
        cases.append((Zc, dims, s))
    res = decide([(dims, s, Zc) for Zc, dims, s in cases])
    full = bad = shared2 = 0; hist = {}
    for (Zc, dims, s), q in zip(cases, res):
        nu = nu_ind(Zc)
        assert not (nu >= s and not q), ('decider misses an induced matching', Zc)   # nu_ind <= Q: validation
        key = (len(Zc), s); h = hist.setdefault(key, [0, 0, 0]); h[0] += 1
        if q:
            full += 1; h[1] += 1
            legs = sum(any(sum(c[f] == v for c in Zc) == 2 for v in range(dims[f])) for f in range(3))
            shared2 += legs >= 2
            if nu != s:
                bad += 1; h[2] += 1
                print('   T1 COUNTEREXAMPLE', sorted(Zc), 's', s, 'nu_ind', nu)
    print('T1 mixed Lemma F over F_2 (no tightness filter): supports %d (distinct after compacting, s <= 3), Q = s in %d '
          '(%d with shared values in at least two legs), of these nu_ind < s: %d' % (len(cases), full, shared2, bad))
    print('   (cells, s): [supports, Q = s, failures]', sorted(hist.items()))

# ---------- T2 ----------
def t2():
    cases = []
    for trial in range(N2):
        q = rnd.choice((2, 3, 3, 4, 4, 4))
        dims = [rnd.choice((3, 4)) for _ in range(3)]
        if q == 4: dims[rnd.randrange(3)] = 3          # Q <= 3, so Q >= 3 means Q = q - 1
        if q == 3 and min(dims) > 3: dims[0] = 3
        dims = tuple(dims)
        parts = []; used = set()
        for _ in range(q):
            while True:
                f = rnd.randrange(3); v = rnd.randrange(dims[f])
                if (f, v) not in used: used.add((f, v)); break
            oth = [g for g in range(3) if g != f]
            P = set()
            dens = rnd.choice((0.15, 0.3, 0.5))
            for a in range(dims[oth[0]]):
                for b in range(dims[oth[1]]):
                    if rnd.random() < dens:
                        c = [0, 0, 0]; c[f] = v; c[oth[0]] = a; c[oth[1]] = b; P.add(tuple(c))
            if not P:
                c = [rnd.randrange(dims[g]) for g in range(3)]; c[f] = v; P.add(tuple(c))
            parts.append(frozenset(P))
        T = frozenset()
        for P in parts: T = T ^ P
        cases.append((dims, q, parts, T))
    # Q(T) >= q - 1 ?  (and Q(T) >= q, to exclude Q = q, when q <= 3)
    a = decide([(dims, q - 1, T) for dims, q, parts, T in cases])
    b = decide([(dims, q, T) if q <= 3 else (dims, 1, frozenset()) for dims, q, parts, T in cases])
    sel = [c for c, x, y in zip(cases, a, b) if x and not y]
    batch = []
    for dims, q, parts, T in sel:
        for P in parts: batch.append((dims, q - 1, T ^ P))
    res = decide(batch); pos = 0; bad = 0; hist = {}; nwasted = {}
    for dims, q, parts, T in sel:
        r = res[pos:pos + q]; pos += q
        h = hist.setdefault(q, [0, 0]); h[0] += 1
        nwasted[sum(r)] = nwasted.get(sum(r), 0) + 1
        if not any(r):
            bad += 1; h[1] += 1
            print('   T2 COUNTEREXAMPLE dims', dims, 'q', q, 'parts', [sorted(P) for P in parts])
    print('T2 W_1 over F_2, arbitrary slice parts: decompositions %d, with Q = q - 1: %d, without a wasted part: %d'
          % (len(cases), len(sel), bad))
    print('   q: [cases with Q = q - 1, failures]', sorted(hist.items()), ' number of removable parts: count', sorted(nwasted.items()))

# ---------- T3 ----------
def t3(cells_x, cells_xp):
    for name, Z, want in (('X', cells_x, (1, 0)), ("X'", cells_xp, (1, 1))):
        Zc, dims = compact(Z)
        r = decide([(dims, 2, Zc), (dims, 3, Zc)])
        print('T3 %s: dims %s, Q >= 2: %d, Q >= 3: %d, nu_ind %d  (expected %s)' % (name, dims, r[0], r[1], nu_ind(Zc), want))

if __name__ == '__main__':
    if '1' in WHICH: t1()
    if '2' in WHICH: t2()
    Xp = [(0, 0, 0), (1, 1, 1), (1, 0, 2), (2, 2, 2), (2, 3, 3)]        # F108
    X = [(0, 0, 0), (1, 1, 1), (1, 0, 2), (2, 2, 2), (2, 1, 3)]         # c7 shares the leg-2 value of c4 (4-cycle closes)
    if '3' in WHICH: t3(X, Xp)
