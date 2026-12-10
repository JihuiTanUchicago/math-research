"""Round 1781 (R821): planted pendant trees on a directed L-cycle (L = 3, 4, 5) with the pendant condition B(s, succ(c)) left FREE (beta_s in {0, 1}),
unlike r1779_planted.py, which imposed beta_s = 0. Basis e_0..e_(L-1): cycle c_0 -> c_1 -> ... -> c_(L-1) -> c_0 (B(c_j, c_(j+1)) = c_j, im M_(c_j) in span(c_j, c_(j-1)));
each further basis vector is a tree node (prob 0.85) with a random parent among the planted nodes (biased to the deepest level): B(parent, v) = parent,
im M_v in span(v, parent), and for level >= 2 B(v, q) = 0 for every planted q of level <= level(v) - 2 (cycle = level 0). Nothing else is imposed.
For each member the planted cycle is analysed with the uniform rule (S = pendants with one arc from C and none to C, sum with the parent outside R_2; levels as in R818):
F(1) = (1_C + 1_S) N = 1_Z(2), (I_k), (N_k), Z(k) = L(k) = T(k), F(k), the tree vector in the left kernel, and the cycle facts: C independent,
B(c_i, c_j) = 0 for non-adjacent i, j, R_2 meets span(C) only in C, pendant lemma (B(s, pred(c)) = 0, B(s, c2) = 0 off pred and succ, beta_s counts).
Round 1782 addition: row categories of selected pendants (row1782_*) and pendant cosets by size and number of selected members (coset1782_*).
Usage: python3 r1781_cycleL.py D L shapes members seed"""
import sys
import random
import runpy

D, L, shapes, members, seed = (int(a) for a in sys.argv[1:6])
sys.argv = ["r1779_planted.py", str(D), "0", "0", "0"]
g = runpy.run_path("/home/claude/math-research/experiments/s41/r1779_planted.py")
Bexpr, rows_of, apply, rank, NV = g["Bexpr"], g["rows_of"], g["apply"], g["rank"], g["NV"]
rng = random.Random(seed)


def solve(cons):
    rows = []
    for (kind, u, v, t) in cons:
        if kind == "eq":
            for k, (mask, const) in enumerate(Bexpr(u, v)):
                rows.append((mask, const ^ ((t >> k) & 1)))
        else:
            ann = [f for f in range(1, 1 << D) if all(bin(f & h).count("1") % 2 == 0 for h in v)]
            basis = []; pv = {}
            for f in ann:
                h0 = f
                while h0:
                    h = h0.bit_length() - 1
                    if h in pv:
                        h0 ^= pv[h]
                    else:
                        pv[h] = h0; basis.append(f); break
            for j in range(D):
                ex = Bexpr(u, 1 << j)
                for f in basis:
                    mask = 0; const = 0
                    for k in range(D):
                        if (f >> k) & 1:
                            mask ^= ex[k][0]; const ^= ex[k][1]
                    rows.append((mask, const))
    piv = {}
    for mask, rhs in rows:
        while mask:
            h = mask.bit_length() - 1
            if h in piv:
                pm, pr = piv[h]; mask ^= pm; rhs ^= pr
            else:
                piv[h] = (mask, rhs); break
        if mask == 0 and rhs:
            return None
    keys = sorted(piv)
    for h in keys:
        pm, pr = piv[h]
        for h2 in keys:
            if h2 != h:
                m2, r2 = piv[h2]
                if (m2 >> h) & 1:
                    piv[h2] = (m2 ^ pm, r2 ^ pr)
    return piv, [w for w in range(NV) if w not in piv]


def sample(piv, free):
    val = 0
    for w in free:
        if rng.random() < 0.5:
            val |= 1 << w
    for h, (pm, pr) in piv.items():
        if pr ^ (bin(pm & val & ~(1 << h)).count("1") & 1):
            val |= 1 << h
    return val


def span(vs):
    out = {0}
    for v in vs:
        out |= {a ^ v for a in out}
    return out


cyc = [1 << j for j in range(L)]
st = {}
def inc(k, n=1):
    st[k] = st.get(k, 0) + n


def analyse(val):
    M = {u: rows_of(val, u) for u in range(1 << D)}
    R = [u for u in range(1, 1 << D) if rank(M[u]) <= 2]
    Rs = set(R)
    if not all(c in Rs for c in cyc):
        inc("cycle not in R_2"); return
    B = lambda a, b: apply(M[a], b)
    arc = lambda a, b: a != b and B(a, b) == a
    if not all(arc(cyc[j], cyc[(j + 1) % L]) for j in range(L)):
        inc("cycle arcs missing"); return
    inc("members")
    out = {u: [v for v in R if arc(u, v)] for u in R}
    inn = {v: [] for v in R}
    for u in R:
        for v in out[u]:
            inn[v].append(u)
    NN = {u: set(out[u]) | {u} for u in R}
    C = cyc; Cs = set(C)
    # cycle facts
    inc("fact_Cindep", rank(C) == L)
    inc("fact_nonadj0", all(B(C[i], C[j]) == 0 for i in range(L) for j in range(L) if (i - j) % L not in (0, 1, L - 1)))
    inc("fact_R2spanC", all(v in Cs for v in span(C) if v in Rs))
    S = []; P = []; par = {}
    for u in R:
        if u in Cs:
            continue
        ins = [c for c in C if u in out[c]]
        if len(ins) == 1 and not any(c in out[u] for c in C):
            P.append(u); par[u] = ins[0]
            j = C.index(ins[0])
            inc("pend_pred0", B(u, C[j - 1]) == 0)
            inc("pend_off0", all(B(u, C[i]) == 0 for i in range(L) if (i - j) % L not in (0, 1, L - 1)))
            bs = B(u, C[(j + 1) % L])
            inc("pend_beta1", bs == ins[0]); inc("pend_betaOK", bs in (0, ins[0])); inc("pendants")
            if (u ^ ins[0]) not in Rs:
                S.append(u)
                if bs == ins[0]:
                    inc("selected_beta1")
    T = [list(C), S]
    # round 1782: row categories of selected pendants and coset sizes
    Ss = set(S); Ps = set(P); spC = span(C)
    for s0 in S:
        for v in NN[s0]:
            if v == s0:
                kk = "diag"
            elif v in Cs:
                kk = "C"
            elif v in Ss:
                kk = "otherS"
            elif v in Ps:
                kk = "ownCosetUnselected" if (v ^ s0) in spC else "otherPendant"
            elif all(B(v, c2) == 0 for c2 in C):
                kk = "annihilatedByC"
            else:
                kk = "other"
            inc("row1782_" + kk)
    seen = set()
    for u in P:
        if u in seen:
            continue
        cos = [v for v in P if (u ^ v) in spC]
        seen |= set(cos)
        inc("coset1782_size%d_sel%d" % (len(cos), sum(1 for v in cos if v in Ss)))
    depth = 1; k = 1
    while k < 7:
        E = [q for lv in T[:k] for q in lv]
        Es = set(E)
        if k >= 2:
            earlier = [q for lv in T[:k - 1] for q in lv]
            ear = set(earlier); prev = set(T[k - 1])
            Lk = []; Tk = []; Zk = []
            for v in R:
                if v in Es:
                    continue
                hp = [q for q in inn[v] if q in prev]
                if len(hp) % 2 == 1 and all(B(v, q) == 0 for q in earlier):
                    Zk.append(v)
                if len(hp) != 1:
                    continue
                if any(v in out[c] or c in out[v] for c in C):
                    continue
                if any(q in Es for q in out[v]) or any(q in ear for q in inn[v]):
                    continue
                Lk.append(v)
                if (v ^ hp[0]) not in Rs:
                    Tk.append(v)
            if not Zk and not Tk:
                break
            T.append(Tk); depth = k
            inc("levels_k%d" % k)
            inc("N_ok_k%d" % k, not any(rank(E + [v]) == rank(E) for v in Zk))
            inc("ZLT_ok_k%d" % k, sorted(Zk) == sorted(Tk) == sorted(Lk))
        else:
            inc("levels_k1")
        E2 = E + T[k]; E2s = set(E2)
        inc("I_ok_k%d" % k, rank(E2) == len(E2))
        acc = {}
        for u in E2:
            for v in NN[u]:
                acc[v] = acc.get(v, 0) ^ 1
        lhs = sorted(v for v, b in acc.items() if b)
        Tks = set(T[k])
        Zn = sorted(v for v in R if v not in E2s and all(B(v, q) == 0 for q in E) and sum(1 for q in inn[v] if q in Tks) % 2 == 1)
        inc("F_ok_k%d" % k, lhs == Zn)
        if not T[k]:
            break
        k += 1
    allv = [q for lv in T[:depth + 1] for q in lv]
    acc = {}
    for u in allv:
        for v in NN[u]:
            acc[v] = acc.get(v, 0) ^ 1
    inc("left_ok", not any(acc.values()))
    inc("depth%d" % depth)


for sh in range(shapes):
    par = {}; level = {j: 0 for j in range(L)}
    planted = list(range(L))
    for v in range(L, D):
        if rng.random() < 0.15:
            continue
        cand = planted[:]
        deep = max(level[q] for q in cand)
        if rng.random() < 0.6:
            cand = [q for q in cand if level[q] == deep] or cand
        p = rng.choice(cand)
        par[v] = p; level[v] = level[p] + 1; planted.append(v)
    cons = []
    for j in range(L):
        cons.append(("eq", cyc[j], cyc[(j + 1) % L], cyc[j]))
        cons.append(("im", cyc[j], [cyc[j], cyc[j - 1]], 0))
    for v in sorted(par):
        p = par[v]; vv = 1 << v; pp = 1 << p
        cons += [("eq", pp, vv, pp), ("im", vv, [vv, pp], 0)]
        if level[v] >= 2:
            for q in planted:
                if q != v and level[q] <= level[v] - 2:
                    cons.append(("eq", vv, 1 << q, 0))
    sol = solve(cons)
    if sol is None:
        inc("shape_inconsistent"); continue
    inc("shapes")
    for m in range(members):
        analyse(sample(*sol))
print("D=%d L=%d" % (D, L))
for k2 in sorted(st):
    print("  %s: %s" % (k2, st[k2]))
