"""Round 1781 (R821 / F392): the term B(s, succ(c)) in {0, c} of the pendant lemma R796 (ii). R819 (i) and R820 (a) used B(s, c2) = 0 for every cycle node c2 other than
the attachment c of a pendant s; R796 only gives B(s, pred(c)) = 0 and B(s, succ(c)) = beta_s c with beta_s in {0, 1}. With beta the coefficient count leaves the candidate
v = p + q + succ(g) (p pendant at g with beta_p = 0, q pendant at succ(g) with beta_q = 1). This program plants it on a directed L-cycle (L = 3, 4, 5) and analyses every member:
cycle c_0 -> c_1 -> ... -> c_(L-1) -> c_0 on e_0..e_(L-1); p = e_L pendant at c_0 (B(p, c_1) = 0); q = e_(L+1) pendant at c_1 with B(q, c_2) = c_1; v = p + q + c_1 with
im M_v in span(v, p); remaining basis vectors free. Also mode plain: only p and q (no condition on v), to measure how often v lies in R_2 by itself, and mode beta: one pendant with beta = 1.
Records: v in R_2, p and q selected, v in Z(2) (annihilated by C, hit oddly by S), v in T(2), q + c_1 in R_2, and the full tree statements of r1779_planted.py for every directed 3-cycle (L = 3).
Usage: python3 r1781_beta.py D L mode members seed   (mode: plant or plain)"""
import sys
import random
import runpy

D, L, mode, members, seed = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], int(sys.argv[4]), int(sys.argv[5])
sys.argv = ["r1779_planted.py", str(D), "0", "0", "0"]
g = runpy.run_path("/home/claude/math-research/experiments/s41/r1779_planted.py")
Bexpr, rows_of, apply, rank, NV, analyse = g["Bexpr"], g["rows_of"], g["apply"], g["rank"], g["NV"], g["analyse"]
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


c = [1 << j for j in range(L)]
cons = []
for j in range(L):
    cons.append(("eq", c[j], c[(j + 1) % L], c[j]))
    cons.append(("im", c[j], [c[j], c[j - 1]], 0))
p, q = 1 << L, 1 << (L + 1)
cons += [("eq", c[0], p, c[0]), ("im", p, [p, c[0]], 0)] + [("eq", p, c[j], 0) for j in range(1, L)]
cons += [("eq", c[1], q, c[1]), ("im", q, [q, c[1]], 0)] + [("eq", q, c[j], (c[1] if j == 2 % L else 0)) for j in range(L) if j != 1]
v = p ^ q ^ c[1]
if mode == "plant":
    cons += [("im", v, [v, p], 0)]
sol = solve(cons)
if sol is None:
    print("system inconsistent"); sys.exit(0)
piv, free = sol
print("D=%d L=%d mode %s: free %d" % (D, L, mode, len(free)))
tally = {}
for m in range(members):
    val = sample(piv, free)
    M = {u: rows_of(val, u) for u in range(1 << D)}
    R2 = {u for u in range(1, 1 << D) if rank(M[u]) <= 2}
    B = lambda a, b: apply(M[a], b)
    arc = lambda a, b: a != b and B(a, b) == a
    if not all(w in R2 for w in c + [p, q]):
        tally["cycle or pendants not in R_2"] = tally.get("cycle or pendants not in R_2", 0) + 1
        continue
    pend = lambda u: u not in c and sum(arc(cc, u) for cc in c) == 1 and not any(arc(u, cc) for cc in c)
    Ssel = [u for u in R2 if pend(u) and (u ^ [cc for cc in c if arc(cc, u)][0]) not in R2]
    vinR = v in R2
    inZ = vinR and v not in Ssel and all(B(v, cc) == 0 for cc in c) and sum(arc(s, v) for s in Ssel) % 2 == 1
    vsel = inZ and (v ^ p) not in R2
    key = (vinR, p in Ssel, q in Ssel, inZ, vsel, (q ^ c[1]) in R2)
    tally[key] = tally.get(key, 0) + 1
    if L == 3:
        analyse(val)
print("tally (v in R_2, p selected, q selected, v in Z(2), v selected, q + c_1 in R_2):")
for k2, n2 in sorted(tally.items(), key=lambda t: -t[1]):
    print("  ", k2, n2)
if L == 3:
    print("tree statements (r1779_planted analyse):", g["st"], sorted(g["bad"].items()), sorted(g["lev"].items()))
