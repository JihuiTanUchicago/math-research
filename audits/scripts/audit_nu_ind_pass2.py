#!/usr/bin/env python3
"""Second AI audit, pass 2 of proofs/NU_IND_NP_HARD_CLAUDE.md (R136).

Pass 1 left open: "more unsatisfiable instances".  This script computes
nu_ind(Z(phi)) EXACTLY by an algorithm that does not use the counting
argument of the proof (only Lemma 0, which is tested against the
definition below):

  for every set M of clause cells put in S, and for every choice, for each
  clause c not in M, of one attachment d(c) that is outside S:
    - clause c in M: its three attachments are outside S (independence) and
      each has a cycle neighbour outside S (not surrounded);
    - clause c not in M: not surrounded iff some attachment is outside S;
    - non-attachment cycle cells have degree 2 and are never surrounded;
  the cycles are then independent of each other: for each cycle a dynamic
  programme gives the largest independent set avoiding a set B of
  attachments, with a subset N of B needing an outside cycle neighbour.
  nu_ind = max over (M, d) of |M| + sum over cycles.   (4^m leaves.)

Tests
 A. explicit support Z(phi) (edge colouring found by backtracking, cells
    with private values): linear, degree 2; nu_ind by the DEFINITION
    (exhaustive search over sets of cells pairwise distinct in every
    coordinate) equals the value of the algorithm, formulas with 1, 2
    clauses; Lemma 0 against the definition on random sets; labels of
    Lemma 2 as written (zero sums, injective per coordinate).
 B. unsatisfiable formulas: the 8-clause formula on 3 variables, and
    formulas obtained by splitting clauses (a b c) -> (a b d), (a b -d),
    9 and 10 clauses, 4 and 5 variables: nu_ind < t; value reported.
 C. the same formulas minus one clause, and random formulas (satisfiable
    ones have nu_ind = t; never nu_ind > t).
Standard library only.  Run time about 3 minutes.
"""
import itertools, random, sys, time

random.seed(1219)
T0 = time.time()


def normalise(phi):
    """phi: list of clauses, clause = 3 literals (var, sign) with distinct
    variables, sign True = positive.  Returns occurrences per variable."""
    occ = {}
    for ci, cl in enumerate(phi):
        assert len({v for v, _ in cl}) == 3
        for li, (v, s) in enumerate(cl):
            occ.setdefault(v, []).append((ci, li, s))
    return occ


def attach_positions(occ):
    """position of occurrence j: 4j + 1 if positive, 4j if negative."""
    pos = {}
    for v, lst in occ.items():
        for j, (ci, li, s) in enumerate(lst):
            pos[(ci, li)] = (v, 4 * j + 1 if s else 4 * j)
    return pos


def satisfiable(phi):
    vs = sorted({v for cl in phi for v, _ in cl})
    for bits in itertools.product([False, True], repeat=len(vs)):
        al = dict(zip(vs, bits))
        if all(any(al[v] == s for v, s in cl) for cl in phi):
            return True
    return False


# ---------------------------------------------------------------- algorithm
def cycle_best(L, B, N, memo):
    key = (L, B, N)
    if key in memo:
        return memo[key]

    def ok(i, a, b, c):
        if b and (a or c):
            return False
        if b and (B >> i & 1):
            return False
        if (N >> i & 1) and a and c:
            return False
        return True

    best = -1
    for x0 in (0, 1):
        for x1 in (0, 1):
            if x0 and x1:
                continue
            st = {(x0, x1): x0 + x1}
            for i in range(2, L):
                nst = {}
                for (a, b), val in st.items():
                    for c in (0, 1):
                        if ok(i - 1, a, b, c):
                            k = (b, c)
                            if nst.get(k, -1) < val + c:
                                nst[k] = val + c
                st = nst
            for (a, b), val in st.items():
                if ok(L - 1, a, b, x0) and ok(0, b, x0, x1):
                    best = max(best, val)
    memo[key] = best
    return best


def nu_ind_exact(phi):
    occ = normalise(phi)
    pos = attach_positions(occ)
    vs = sorted(occ)
    vidx = {v: i for i, v in enumerate(vs)}
    Ls = [4 * len(occ[v]) for v in vs]
    m = len(phi)
    att = [[(vidx[pos[(ci, li)][0]], pos[(ci, li)][1]) for li in range(3)] for ci in range(m)]
    memo = {}
    best = [-1]
    B = [0] * len(vs)
    N = [0] * len(vs)

    def rec(ci, inM):
        if ci == m:
            tot = inM
            for x in range(len(vs)):
                r = cycle_best(Ls[x], B[x], N[x], memo)
                if r < 0:
                    return
                tot += r
            if tot > best[0]:
                best[0] = tot
            return
        # clause ci in M
        for (x, p) in att[ci]:
            B[x] |= 1 << p
            N[x] |= 1 << p
        rec(ci + 1, inM + 1)
        for (x, p) in att[ci]:
            B[x] &= ~(1 << p)
            N[x] &= ~(1 << p)
        # clause ci not in M: designate one attachment outside S
        for (x, p) in att[ci]:
            B[x] |= 1 << p
            rec(ci + 1, inM)
            B[x] &= ~(1 << p)

    rec(0, 0)
    t = sum(2 * len(occ[v]) for v in vs)
    return best[0], t


# ------------------------------------------------------- explicit support
def build_support(phi):
    """Z(phi) as a list of cells (a_1, a_2, a_3); values are edge names or
    private names.  Colouring of each cycle by backtracking (any proper
    colouring with the prescribed pairs at the attachments)."""
    occ = normalise(phi)
    pos = attach_positions(occ)
    cells = {}            # vertex -> [v1, v2, v3]
    info = {}
    for v, lst in occ.items():
        L = 4 * len(lst)
        forb = {}         # position -> colour of the clause edge
        for (ci, li), (vv, p) in pos.items():
            if vv == v:
                forb[p] = li
        col = [None] * L  # colour of e_i = v_i v_{i+1}

        def bt(i):
            if i == L:
                # vertex 0 sees e_{L-1}, e_0
                return col[L - 1] != col[0] and (0 not in forb or forb[0] not in (col[L - 1], col[0]))
            for c in range(3):
                # vertex i sees e_{i-1} (if i >= 1) and e_i
                if i >= 1 and col[i - 1] == c:
                    continue
                if i in forb and forb[i] == c:
                    continue
                if (i + 1) % L in forb and forb[(i + 1) % L] == c:
                    continue
                col[i] = c
                if bt(i + 1):
                    return True
            col[i] = None
            return False

        assert bt(0), "Lemma 1 fails"
        info[v] = (L, col)
        for i in range(L):
            cell = [None] * 3
            cell[col[i]] = ("e", v, i)
            assert cell[col[(i - 1) % L]] is None
            cell[col[(i - 1) % L]] = ("e", v, (i - 1) % L)
            if i in forb:
                assert cell[forb[i]] is None
            cells[("v", v, i)] = cell
    for ci in range(len(phi)):
        cell = [None] * 3
        for li in range(3):
            v, p = pos[(ci, li)]
            name = ("c", ci, li)
            cell[li] = name
            assert cells[("v", v, p)][li] is None
            cells[("v", v, p)][li] = name
        cells[("cl", ci)] = cell
    for k, cell in cells.items():
        for f in range(3):
            if cell[f] is None:
                cell[f] = ("priv", k)
    return cells, info, pos, occ


def check_linear_degree2(cells):
    for f in range(3):
        cnt = {}
        for c in cells.values():
            cnt[c[f]] = cnt.get(c[f], 0) + 1
        assert max(cnt.values()) <= 2
    cl = list(cells.values())
    for a, b in itertools.combinations(cl, 2):
        assert sum(a[f] == b[f] for f in range(3)) <= 1


def is_induced_def(cells, S):
    """the definition of Section 0."""
    Sf = [set(cells[k][f] for k in S) for f in range(3)]
    if any(len(Sf[f]) != len(S) for f in range(3)):
        return False
    Sset = set(S)
    for k, c in cells.items():
        if k not in Sset and all(c[f] in Sf[f] for f in range(3)):
            return False
    return True


def neighbours(cells):
    by = {}
    for k, c in cells.items():
        for f in range(3):
            by.setdefault((f, c[f]), []).append(k)
    nb = {k: set() for k in cells}
    for lst in by.values():
        if len(lst) == 2:
            nb[lst[0]].add(lst[1])
            nb[lst[1]].add(lst[0])
    return nb


def is_induced_lemma0(nb, S):
    Sset = set(S)
    for k in Sset:
        if nb[k] & Sset:
            return False
    for k in nb:
        if k not in Sset and len(nb[k]) == 3 and nb[k] <= Sset:
            return False
    return True


def nu_ind_by_definition(cells):
    keys = list(cells)
    best = [0]

    def rec(i, S, used):
        if len(S) + (len(keys) - i) <= best[0]:
            return
        if i == len(keys):
            if is_induced_def(cells, S):
                best[0] = len(S)
            return
        k = keys[i]
        c = cells[k]
        if all((f, c[f]) not in used for f in range(3)):
            add = {(f, c[f]) for f in range(3)}
            rec(i + 1, S + [k], used | add)
        rec(i + 1, S, used)

    rec(0, [], frozenset())
    return best[0]


def lemma2_labels(phi, cells, info, pos, occ):
    """labels exactly as in the proof of Lemma 2; g = e_{p-1}, h = e_p."""
    x = {}
    for v, (L, col) in info.items():
        for i in range(L):
            x[("e", v, i)] = random.randrange(1, 10 ** 12)
    lab = dict(x)
    gh = {}
    for (ci, li), (v, p) in pos.items():
        L = info[v][0]
        gh[(ci, li)] = (("e", v, (p - 1) % L), ("e", v, p))
    for ci in range(len(phi)):
        g1 = gh[(ci, 0)][0]
        lab[g1] = -(lab[gh[(ci, 0)][1]] + sum(x[e] for li in (1, 2) for e in gh[(ci, li)]))
    # no dependent edge occurs in the formula of another one: the right
    # sides above used x (free values) for attachments 2, 3 and h_1; check
    dep = {gh[(ci, 0)][0] for ci in range(len(phi))}
    for ci in range(len(phi)):
        for e in [gh[(ci, 0)][1]] + [e for li in (1, 2) for e in gh[(ci, li)]]:
            assert e not in dep
    for (ci, li), (g, h) in gh.items():
        lab[("c", ci, li)] = -(lab[g] + lab[h])
    for k, cell in cells.items():
        for f in range(3):
            if cell[f][0] == "priv":
                others = [cell[ff] for ff in range(3) if ff != f]
                assert all(o[0] == "e" for o in others)
                lab[cell[f]] = -(lab[others[0]] + lab[others[1]])
    for k, cell in cells.items():
        assert sum(lab[cell[f]] for f in range(3)) == 0, (k, cell)
    for f in range(3):
        vals = {cell[f] for cell in cells.values()}
        assert len({lab[v] for v in vals}) == len(vals)
    return True


def rand_formula(nv, m):
    return [tuple((v, random.random() < 0.5) for v in random.sample(range(nv), 3)) for _ in range(m)]


# ------------------------------------------------------------------ test A
nA = 0
lem0 = [0, 0]
for trial in range(14):
    m = 1 if trial < 3 else 2
    phi = rand_formula(random.choice([3, 4, 5]), m)
    cells, info, pos, occ = build_support(phi)
    check_linear_degree2(cells)
    lemma2_labels(phi, cells, info, pos, occ)
    v_def = nu_ind_by_definition(cells)
    v_alg, t = nu_ind_exact(phi)
    assert v_def == v_alg == t, (phi, v_def, v_alg, t)
    nA += 1
print("A1: %d formulas with 1 or 2 clauses: support linear of degree 2, Lemma 2 labels, "
      "nu_ind by the definition = value of the algorithm = t  [%.0fs]" % (nA, time.time() - T0))
for trial in range(60):
    phi = rand_formula(random.choice([3, 4, 5, 6]), random.randint(2, 9))
    cells, info, pos, occ = build_support(phi)
    check_linear_degree2(cells)
    lemma2_labels(phi, cells, info, pos, occ)
    nb = neighbours(cells)
    keys = list(cells)
    for _ in range(150):
        # near-alternating sets with noise, so that both answers occur
        S = []
        for v, (L, col) in info.items():
            par = random.randrange(2)
            S += [("v", v, i) for i in range(L) if i % 2 == par and random.random() < 0.93]
        S += [k for k in keys if k[0] == "cl" and random.random() < 0.15]
        if random.random() < 0.3:
            S.append(random.choice(keys))
        S = list(set(S))
        a = is_induced_def(cells, S)
        assert a == is_induced_lemma0(nb, S)
        lem0[a] += 1
print("A2: 60 formulas (2 to 9 clauses): linear, degree 2, Lemma 2 labels as written; "
      "Lemma 0 = definition on %d random sets (%d induced, %d not)  [%.0fs]"
      % (sum(lem0), lem0[1], lem0[0], time.time() - T0))

# ------------------------------------------------------------------ test B
base = [tuple((v, bool(b >> v & 1)) for v in range(3)) for b in range(8)]
assert not satisfiable(base)


def split(phi, newvars):
    phi = list(phi)
    i = random.randrange(len(phi))
    cl = list(phi[i])
    drop = random.randrange(3)
    keep = [l for j, l in enumerate(cl) if j != drop]
    cand = [d for d in newvars if d not in {v for v, _ in keep}]
    d = random.choice(cand)
    a = keep + [(d, True)]
    b = keep + [(d, False)]
    random.shuffle(a)
    random.shuffle(b)
    return phi[:i] + [tuple(a), tuple(b)] + phi[i + 1:]


unsat = [("8 clauses, 3 variables", base)]
for j in range(10):
    unsat.append(("9 clauses (one split)", split(base, [3, 4])))
for j in range(4):
    unsat.append(("10 clauses (two splits)", split(split(base, [3, 4]), [0, 1, 2, 3, 4])))
gaps = {}
sat_minus = 0
for name, phi in unsat:
    assert not satisfiable(phi)
    v, t = nu_ind_exact(phi)
    assert v < t, (phi, v, t)
    gaps.setdefault((name, t - v), 0)
    gaps[(name, t - v)] += 1
    if name.startswith("8"):
        print("B: 8-clause formula: nu_ind = %d, t = %d  [%.0fs]" % (v, t, time.time() - T0))
    if len(phi) <= 9:
        # control: delete one clause; if satisfiable the value must be t
        i = random.randrange(len(phi))
        psi = phi[:i] + phi[i + 1:]
        v2, t2 = nu_ind_exact(psi)
        assert v2 <= t2 and (v2 == t2) == satisfiable(psi)
        sat_minus += satisfiable(psi)
print("B: %d unsatisfiable formulas, all with nu_ind < t; (family, t - nu_ind): %s; "
      "controls with one clause deleted: %d satisfiable, value t  [%.0fs]"
      % (len(unsat), dict(sorted(gaps.items())), sat_minus, time.time() - T0))

# ------------------------------------------------------------------ test C
res = {}
for trial in range(60):
    nv = random.choice([3, 3, 4, 5])
    phi = rand_formula(nv, random.randint(3, 8))
    v, t = nu_ind_exact(phi)
    s = satisfiable(phi)
    assert v <= t and (v == t) == s, (phi, v, t, s)
    res[s] = res.get(s, 0) + 1
print("C: 60 random formulas (3 to 8 clauses): nu_ind <= t, equality iff satisfiable; "
      "satisfiable/unsatisfiable counts %s  [%.0fs]" % (res, time.time() - T0))
print("all tests passed")
