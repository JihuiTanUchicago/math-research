"""Round 488: decide ADD-K2, s(T + xuv) = 3, for random 6-variable cubics T with s(T) = 2 (a-strength, F2, square-free algebra E).
Method (sources/claude-session/ADDITIVITY.md): forms of a 2-pair decomposition span a killer of dim <= 4.
 * Killers of S = T + xuv of dim <= 4 are classified with Lemma SPLIT, but here we simply ENUMERATE all subspaces of F2^9 of
   dim <= 4 that are killers, restricted by SPLIT to the shapes K1 + K2 (K1 in V1, K2 in V2) and graph shapes; to stay safe we
   do a direct exhaustive enumeration over the shapes allowed by SPLIT and re-check every candidate killer by substitution.
 * Lemma FO on each 4-dim killer with independent forms; SAT restricted to the killer as fallback (forms confined to K)."""
import itertools, random, sys, time
from r487 import strength, sat_decomp, check

N = 9
def mul_lin(poly, form):            # poly: set of monomial bitmasks; form: bitmask of variables; square-free product
    out = set()
    for m in poly:
        for i in range(N):
            if form >> i & 1 and not m >> i & 1:
                out ^= {m | 1 << i}
    return out
def substitute(T, img):              # T: set of monomial bitmasks; img[i]: linear form (bitmask) replacing v_i
    out = set()
    for m in T:
        p = {0}
        for i in range(N):
            if m >> i & 1: p = mul_lin(p, img[i])
        out ^= p
    return out
def xorsum(it):
    v = 0
    for x in it: v ^= x
    return v

def rref(basis):
    rows = []
    for b in basis:
        for r in rows:
            if b ^ r < b and (b >> (r.bit_length() - 1)) & 1: b ^= r
        if b:
            rows = [r ^ b if (r >> (b.bit_length() - 1)) & 1 else r for r in rows] + [b]
    return rows
def is_killer(T, basis):
    rows = rref(basis)
    img = [1 << i for i in range(N)]
    for r in rows:                   # pivot = top bit; in E/(K): v_p = r - v_p
        p = r.bit_length() - 1; img[p] = r ^ (1 << p)
    return not substitute(T, img), len(rows)
def subspaces(vars_, d):            # all d-dim subspaces of the span of the given variable bits, as rref bases
    vecs = [sum(1 << vars_[i] for i in range(len(vars_)) if c >> i & 1) for c in range(1, 1 << len(vars_))]
    seen = set()
    for combo in itertools.combinations(vecs, d):
        r = tuple(sorted(rref(list(combo))))
        if len(r) == d and r not in seen:
            seen.add(r); yield list(r)
def coords(basis):                   # invertible change of variables: y_j = basis[j] (j < d), complement unit vectors
    rows = list(basis); full = rref(rows)
    for i in range(N):
        if len(rref(rows + [1 << i])) > len(rref(rows)): rows.append(1 << i)
    return rows                      # y_j = <rows[j], v>
def to_y(T, rows):                   # express T in y-coordinates: v = A^{-1} y
    # solve: v_i as linear form in y. Build matrix A (rows = y_j in v) and invert over F2.
    A = [r for r in rows]; Inv = [1 << j for j in range(N)]
    A = A[:]; 
    for col in range(N):
        piv = next(j for j in range(col, N) if A[j] >> col & 1)
        A[col], A[piv] = A[piv], A[col]; Inv[col], Inv[piv] = Inv[piv], Inv[col]
        for j in range(N):
            if j != col and A[j] >> col & 1: A[j] ^= A[col]; Inv[j] ^= Inv[col]
    # now A = I, Inv = A_orig^{-1} rows: y = A_orig v  =>  v = Inv y, row i of Inv gives v_i in terms of y
    img = [Inv[i] for i in range(N)]
    return substitute(T, img)
def fo_test(Sy, d):                  # forms y_0..y_{d-1} basis of K (d = 4): forced quadrics and full-rank pi search
    Kmask = (1 << d) - 1
    C = [set() for _ in range(d)]
    for m in Sy:
        k = m & Kmask
        if bin(k).count('1') == 1: C[k.bit_length() - 1].add(m & ~Kmask)
    pairs = list(itertools.combinations(range(d), 2))
    prods = []
    for j, k in pairs:
        pr = set()
        for a in C[j]:
            for b in C[k]:
                if not a & b: pr ^= {a | b}
        prods.append(pr)
    good = []
    for bits in range(1, 1 << len(pairs)):
        tot = set()
        for idx in range(len(pairs)):
            if bits >> idx & 1: tot ^= prods[idx]
        if tot: continue
        pi = {pairs[i]: bits >> i & 1 for i in range(len(pairs))}
        if d == 4 and (pi[(0,1)] & pi[(2,3)]) ^ (pi[(0,2)] & pi[(1,3)]) ^ (pi[(0,3)] & pi[(1,2)]): good.append(bits)
    return good
def restricted_sat(Sy, d, t=2):
    Tset = {frozenset(i for i in range(N) if m >> i & 1) for m in Sy}
    return sat_decomp(Tset, N, t, None, form_vars=range(d))

def run(seed, want):
    rng = random.Random(seed); done = 0
    V1 = list(range(6)); V2 = [6, 7, 8]
    while done < want:
        T = {sum(1 << i for i in c) for c in itertools.combinations(V1, 3) if rng.random() < 0.5}
        s, _ = strength({frozenset(i for i in range(6) if m >> i & 1) for m in T}, 6)
        if s != 2: continue
        t0 = time.time()
        lam = next(d for d in range(1, 7) if any(is_killer(T, b)[0] for b in subspaces(V1, d)))
        S = T | {(1 << 6) | (1 << 7) | (1 << 8)}
        # killers of S of dim exactly 4 (every killer of dim <= 4 lies in one, if dim < 4 forms are dependent -> handled by SAT below)
        cand = []
        if lam <= 3:
            for d1 in range(max(lam, 1), 4):
                for K1 in subspaces(V1, d1):
                    if not is_killer(T, K1)[0]: continue
                    for K2 in subspaces(V2, 4 - d1):
                        cand.append(K1 + K2)
        if lam <= 2:   # graph shapes of SPLIT: a <= 1 form inside V1, 3-dim graph between D1 in V1 and V2
            for a in (0, 1):
                for KA in (subspaces(V1, a) if a else [[]]):
                    for D1 in subspaces(V1, 3):
                        for img in itertools.permutations(range(1, 8), 3):
                            B = [D1[i] | sum(1 << (V2[0] + j) for j in range(3) if img[i] >> j & 1) for i in range(3)]
                            if len(rref([b >> V2[0] for b in B])) < 3: continue
                            K = KA + B
                            if len(rref(K)) == len(K) and is_killer(S, K)[0]: cand.append(K)
        cand = [K for K in cand if is_killer(S, K)[0]]
        uniq = {tuple(sorted(rref(K))) for K in cand}
        verdict = 'NO 2-PAIR DECOMPOSITION (s(S)=3)'; nfo = nsat = 0
        for K in uniq:
            K = list(K); d = len(K)
            Sy = to_y(S, coords(K))
            if d == 4 and not fo_test(Sy, d): nfo += 1; continue
            nsat += 1
            dec = restricted_sat(Sy, d)
            if dec is not None: verdict = 'COUNTEREXAMPLE'; break
        print(f'seed {seed} #{done}: |T|={len(T)} s(T)=2 lambda(T)={lam} killers(S,dim4)={len(uniq)} FO-excluded={nfo} SAT-UNSAT={nsat if verdict[0]=="N" else nsat-1} -> {verdict}  {time.time()-t0:.1f}s', flush=True)
        done += 1

def symplectic_basis(bits, d=4):
    pairs = list(itertools.combinations(range(d), 2))
    pi = [[0]*d for _ in range(d)]
    for i,(j,k) in enumerate(pairs):
        if bits >> i & 1: pi[j][k] = pi[k][j] = 1
    B = lambda a, b: sum(a >> j & 1 & (b >> k & 1) & pi[j][k] for j in range(d) for k in range(d)) & 1
    vecs = [1 << j for j in range(d)]; out = []
    while vecs:
        e = vecs[0]; f = next(v for v in vecs if B(e, v))
        out += [e, f]
        rest = []
        for v in vecs:
            w = v ^ (B(v, f) * e) ^ (B(v, e) * f)
            if w and len(rref(out + rest + [w])) > len(rref(out + rest)): rest.append(w)
        vecs = rest
    return out                     # coefficient vectors in the y_0..y_3 basis
def fixed_test(Sy, bits, budget):
    g = symplectic_basis(bits)
    rows = coords(g)               # z = new coordinates in y-space
    Sz = to_y(Sy, rows)
    Tset = {frozenset(i for i in range(N) if m >> i & 1) for m in Sz}
    import r487
    dec = sat_decomp(Tset, N, 2, budget, fixed_forms=[(1, 2), (4, 8)])
    return 'SAT' if dec else ('UNK' if r487.LAST_UNKNOWN else 'UNSAT'), dec, Tset

def ess_dim(P, n=N):                 # dimension of the essential variable space of a cubic in E (span of 2nd derivatives' supports)
    # derivative d/dv_i P (square-free): monomials containing i, remove i; essential space = span of all linear forms d^2 P/dv_i dv_j
    lins = []
    for i in range(n):
        for j in range(i + 1, n):
            f = 0
            for m in P:
                if m >> i & 1 and m >> j & 1: f ^= m & ~(1 << i) & ~(1 << j)
            if f: lins.append(f)
    return len(rref(lins))
def forms_for_rank(K):               # all slot assignments (l1,m1,l2,m2) up to Sp(4) for a killer K of dim r (rref basis in v-coords)
    r = len(K); out = []
    span = lambda vs: rref(vs)
    if r == 4:
        return None                  # handled by FO + symplectic basis
    bases = [list(p) for p in itertools.permutations([xorsum(K[i] for i in range(r) if c >> i & 1) for c in range(1, 1 << r)], r)
             if len(rref(list(p))) == r]
    # Sp(4)-stabilizer reduction: r=3 -> m1 only matters modulo span(l2,m2) and the basis of that plane only up to SL2;
    # r=2 and r=1 -> a single representative per shape.
    vecs = [xorsum(K[i] for i in range(r) if c >> i & 1) for c in range(1, 1 << r)]
    if r == 3:
        for P in itertools.combinations(vecs, 2):
            if len(rref(list(P))) < 2: continue
            m1 = next(v for v in vecs if len(rref(list(P) + [v])) == 3)
            out.append((0, m1, P[0], P[1]))
    if r == 2: out += [(0, K[0], 0, K[1]), (0, 0, K[0], K[1])]
    if r == 1: out.append((0, K[0], 0, 0))
    return list(set(out))
def fixed_v(S, slots, budget=10**6):
    import r487
    Tset = {frozenset(i for i in range(N) if m >> i & 1) for m in S}
    l1, m1, l2, m2 = slots
    dec = sat_decomp(Tset, N, 2, budget, fixed_forms=[(l1, m1), (l2, m2)])
    return ('SAT' if dec else ('UNK' if r487.LAST_UNKNOWN else 'UNSAT')), dec, Tset

VERBOSE = False
INCLUDE_NONSPLIT = True
ONLY_NONSPLIT = False   # control mode: keep only the zero-reduction non-split candidates (and drop rank<=3 killers)
SKIP_RANK4 = False
def fo3_excluded(S, slots):
    """Rank-3 slots (0, m1, l2, m2): by (L) with independent forms, A1 = C_m1, B2 = C_l2, A2 = C_m2 mod (K'); (S) mod (K') reads
    C_m1 * B1 + C_l2 * C_m2 = 0 with B1 free. Excluded iff C_l2 C_m2 is not in C_m1 * (quadrics) mod (K')."""
    _, m1, l2, m2 = slots
    Sy = to_y(S, coords([m1, l2, m2]))
    C = [set(), set(), set()]
    for m in Sy:
        k = m & 7
        if bin(k).count('1') == 1: C[k.bit_length() - 1].add(m & ~7)
    def prod(P, Q):
        out = set()
        for a in P:
            for b in Q:
                if not a & b: out ^= {a | b}
        return out
    target = prod(C[1], C[2])
    gens = [prod(C[0], {sum(1 << i for i in q)}) for q in itertools.combinations(range(3, N), 2)]
    idx = {}
    def vec(P):
        v = 0
        for m in P:
            if m not in idx: idx[m] = len(idx)
            v |= 1 << idx[m]
        return v
    basis = rref([vec(g) for g in gens])
    t = vec(target)
    return len(rref(basis + [t])) > len(basis)
def decide(S, T, V1=list(range(6)), V2=[6, 7, 8], control=False):
    stats = {'k4': 0, 'fo_excl': 0, 'fixed4': 0, 'k_small': 0, 'fixed_small': 0, 'unk': 0, 'graphf': 0}
    lam = next(d for d in range(1, 7) if any(is_killer(T, b)[0] for b in subspaces(V1, d)))
    K4, Ksmall = set(), set()
    kill_T = {d: [b for b in subspaces(V1, d) if is_killer(T, b)[0]] for d in range(1, 5)}
    if control:
        for d in range(1, 5):
            for K1 in kill_T[d]: (K4 if d == 4 else Ksmall).add(tuple(sorted(rref(K1))))
    else:
        for d1 in range(1, 4):
            for K1 in kill_T[d1]:
                for d2 in range(1, 5 - d1):
                    # GL3(F2) on <x,u,v> fixes xuv exactly in E (product of 3 independent forms = det * xuv) and fixes T,
                    # and is transitive on d2-dim subspaces of <x,u,v>: one representative per d2 suffices.
                    for K2 in ([[1 << V2[0]]] if d2 == 1 else [[1 << V2[0], 1 << V2[1]]] if d2 == 2 else [[1 << v for v in V2]]):
                        K = tuple(sorted(rref(K1 + K2)))
                        (K4 if len(K) == 4 else Ksmall).add(K)
        # NON-SPLIT shapes with zero reductions (Lemma SPLIT, c >= 1): K cap V1 = K1 a killer of T, K cap V2 nonzero (one rep <x> by GL3),
        # plus a graph part; covered by ALL 4-dim superspaces of K1 + <x> for dim-2 killers K1 (added round 496; missing before).
        if INCLUDE_NONSPLIT:
            for K1 in kill_T[2]:
                base = rref(K1 + [1 << V2[0]])
                for w in range(1, 1 << N):
                    if len(rref(base + [w])) == 4: K4.add(tuple(sorted(rref(base + [w]))))
        if ONLY_NONSPLIT:
            split = set()
            for d1 in range(1, 4):
                for K1 in kill_T[d1]:
                    for d2 in range(1, 5 - d1):
                        for K2 in subspaces(V2, d2): split.add(tuple(sorted(rref(K1 + K2))))
            K4 = {K for K in K4 if K not in split}; Ksmall = set()
            return_after = True
        # graph shapes (SPLIT, c = 3): need a = 1 and T mod f with <= 3 essential variables
        for f in ([] if ONLY_NONSPLIT else [b[0] for b in subspaces(V1, 1)]):
            img = [1 << i for i in range(N)]; p = f.bit_length() - 1; img[p] = f ^ (1 << p)
            Tb = substitute(T, img)
            if Tb and ess_dim(Tb) <= 3:
                stats['graphf'] += 1
                for D1 in subspaces([i for i in V1 if i != p], 3):
                    for perm in itertools.permutations(range(1, 8), 3):
                        B = [D1[i] | sum(1 << (V2[0] + j) for j in range(3) if perm[i] >> j & 1) for i in range(3)]
                        if len(rref([b >> V2[0] for b in B])) < 3: continue
                        K = [f] + B
                        if len(rref(K)) == 4 and is_killer(S, K)[0]: K4.add(tuple(sorted(rref(K))))
    # split candidates K1 + K2 are killers automatically (K1 kills T; any nonzero form in span(x,u,v) kills xuv in E over F2);
    # graph candidates were checked when generated; the control path uses killers of T only.
    stats['k4'] = len(K4); stats['k_small'] = len(Ksmall)
    tp=time.time()
    if VERBOSE: print('  killers', len(K4), len(Ksmall), 'graphf', stats['graphf'], flush=True)
    for K in (K4 if not SKIP_RANK4 else []):
        Sy = to_y(S, coords(list(K))); good = fo_test(Sy, 4)
        if not good: stats['fo_excl'] += 1; continue
        for bits in good:
            r, dec, Ts = fixed_test(Sy, bits, 10**6); stats['fixed4'] += 1
            if r == 'SAT': assert check(Ts, N, dec); return 'SAT', lam, stats
            if r == 'UNK': stats['unk'] += 1
    if VERBOSE: print('  rank4 phase %.1fs' % (time.time()-tp), stats, flush=True); tp=time.time()
    for K in Ksmall:
        for slots in forms_for_rank(list(K)):
            if len(K) == 3 and fo3_excluded(S, slots): stats['fo3_excl'] = stats.get('fo3_excl', 0) + 1; continue
            r, dec, Ts = fixed_v(S, slots); stats['fixed_small'] += 1
            if r == 'SAT': assert check(Ts, N, dec); return 'SAT', lam, stats
            if r == 'UNK': stats['unk'] += 1
    return ('UNSAT' if stats['unk'] == 0 else 'UNKNOWN'), lam, stats

def main(seed, want, control=False):
    rng = random.Random(seed); done = 0
    while done < want:
        T = {sum(1 << i for i in c) for c in itertools.combinations(range(6), 3) if rng.random() < 0.5}
        s, _ = strength({frozenset(i for i in range(6) if m >> i & 1) for m in T}, 6)
        if s != 2: continue
        t0 = time.time()
        S = T if control else T | {7 << 6}
        res, lam, st = decide(S, T, control=control)
        tag = 'CONTROL T alone, 2 pairs' if control else 'S=T+xuv, 2 pairs'
        print(f'seed {seed} #{done}: |T|={len(T)} lambda(T)={lam} {tag}: {res} {st} {time.time()-t0:.1f}s', flush=True)
        done += 1

if __name__ == '__main__':
    main(int(sys.argv[1]), int(sys.argv[2]), len(sys.argv) > 3)
