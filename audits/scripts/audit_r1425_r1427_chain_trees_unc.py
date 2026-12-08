# Second AI audit, run 106: Sections 286 to 288 of proofs/MILESTONE_B_FILTERS_CLAUDE.md (R468 CHAIN1, R469 TREE,
# R470 UNC). Independent of experiments/s41 (no imports from there). Python 3 standard library only.
# Reusable: tree evaluator on edge bitmasks (terms / D / minimal switching size), share(), threshold p in log space.
import itertools, math
from math import comb, lgamma, log, exp

def emask(k):
    idx = {}
    for i, e in enumerate(itertools.combinations(range(k), 2)): idx[e] = i
    return idx
def tmask(T, idx):
    m = 0
    for e in itertools.combinations(sorted(T), 2): m |= 1 << idx[e]
    return m

# ---------- trees ----------
def chain(k):
    tris = list(itertools.combinations(range(k), 3)); node = ('leaf', tris[0])
    for T in tris[1:]: node = ('and', [node, ('leaf', T)])
    return node
def balanced(k):   # pairing convention of Section 284: adjacent nodes, level by level
    nodes = [('leaf', T) for T in itertools.combinations(range(k), 3)]
    while len(nodes) > 1:
        nodes = [('and', nodes[i:i+2]) if i + 1 < len(nodes) else nodes[i] for i in range(0, len(nodes), 2)]
    return nodes[0]
def drop3(W):
    W = tuple(W)
    if len(W) == 3: return ('leaf', W)
    return ('and', [drop3(W[:i] + W[i+1:]) for i in range(3)])
def orchain(k):
    node = ('leaf', (0, 1, 2))
    for j in range(3, k):
        node = ('and', [node, ('or', [('leaf', (a, b, j)) for a, b in itertools.combinations(range(j), 2)])])
    return node

def share(root, k, L2, ps, cond=True):
    """P[some AND-gate error on the tree is large | K not a clique in X] (exact, all X-patterns inside K)."""
    idx = emask(k); full = (1 << len(idx)) - 1
    memo = {}
    def terms(node):
        key = id(node)
        if key in memo: return memo[key]
        if node[0] == 'leaf': r = {frozenset(node[1])}
        elif node[0] == 'or': r = set().union(*[terms(c) for c in node[1]])
        else:
            cur = {frozenset()}
            for c in node[1]: cur = {A | B for A in cur for B in terms(c) if len(A | B) <= L2}
            r = cur
        memo[key] = r; return r
    gates = []
    def collect(node):
        if node[0] == 'leaf': return
        if node[0] == 'and':
            gates.append(([[tmask(T, idx) for T in terms(c)] for c in node[1]], [tmask(T, idx) for T in terms(node)]))
        for c in node[1]: collect(c)
    collect(root)
    def D(g, G):
        ins, own = g
        return all(any(m & G == m for m in ms) for ms in ins) and not any(m & G == m for m in own)
    live = [g for g in gates if D(g, full)]           # only these can err at Y (V = K)
    plants = [(r, tmask(B, idx)) for r in range(2, k + 1) for B in itertools.combinations(range(k), r)]
    cnt = {}
    for X in range(full):                              # K not a clique in X
        large = False; kinds = []
        for g in live:
            if D(g, X): kinds.append('X'); continue
            a = next(r for r, pm in plants if D(g, X | pm))
            kinds.append('large' if a > L2 else 'small')
        c = bin(X).count('1')
        key = (c, 'large' in kinds, tuple(kinds) if len(live) == 1 else None)
        cnt[key] = cnt.get(key, 0) + 1
    out = []
    E = len(idx)
    for p in ps:
        tot = sum(v * p**c * (1-p)**(E-c) for (c, h, kk), v in cnt.items())
        lg = sum(v * p**c * (1-p)**(E-c) for (c, h, kk), v in cnt.items() if h)
        out.append(lg / tot if cond else lg)
    return out, len(live)

ps = [0.43, 0.34, 0.24, 0.14]
print("A. CHAIN1 (ii)-(iii): closed form vs enumeration of the tree")
def chain_closed(L2, p):
    # H = clique on U (|U| = L2) plus w joined to vertices 0, 1. Inclusion-exclusion over uncovered sets by type:
    # (w in S?, a of {0,1} in S, b of the other L2-2 in S).
    tot = 0.0
    for wi in (0, 1):
        for a in range(3):
            for b in range(L2 - 1):
                s = a + b
                e = comb(L2, 2) - comb(L2 - s, 2) + (2 if wi else a)
                tot += (-1)**(wi + s) * comb(2, a) * comb(L2 - 2, b) * p**e
    return tot
for k, L2 in [(5, 3), (5, 4), (6, 5)]:
    en, nl = share(chain(k), k, L2, ps, cond=False)
    print(" chain k", k, "L2", L2, "erring gates at Y:", nl, "enum large", [round(x, 4) for x in en],
          "closed", [round(chain_closed(L2, p), 4) for p in ps])
print(" table rows of 286: (5,3,.43)", round(chain_closed(3, .43), 3), "(5,3,.20)", round(chain_closed(3, .20), 3),
      "(5,4,.34)", round(chain_closed(4, .34), 3), "(6,5,.34)", round(chain_closed(5, .34), 3),
      "(6,5,.135)", round(chain_closed(5, .135), 3), "(44,22,.14)", round(chain_closed(22, .14), 4))
print(" k = 12..44, L2 = k/2, p = 0.14:", [round(chain_closed(k // 2, 0.14), 4) for k in (12, 16, 20, 30, 44)])
print(" 1 - p^2 at p = 0.14:", round(1 - 0.14**2, 4), " union bound sum_v p^deg (L2 = 22):",
      0.14**2 + 2 * 0.14**22 + 20 * 0.14**21)

print("B. threshold p (mu = 1) and extra k-cliques of Y sharing j vertices with K, k = ln n")
def lC(n_ln, k):   # ln C(n, k) for huge n given ln n
    return k * n_ln - lgamma(k + 1)
for bits in (64, 256, 1024):
    ln_n = bits * log(2); k = int(ln_n)
    lp = -lC(ln_n, k) / comb(k, 2); p = exp(lp)
    terms = {}
    for j in range(0, k):
        terms[j] = (lgamma(k+1) - lgamma(j+1) - lgamma(k-j+1)) + lC(ln_n, k - j) + (comb(k, 2) - comb(j, 2)) * lp
    top = sorted(terms, key=lambda j: -terms[j])[:4]
    s2 = sum(exp(terms[j]) for j in range(2, k))
    print(" bits", bits, "k", k, "p", round(p, 4), "1-p^2", round(1 - p*p, 4),
          "| j=0 term", round(exp(terms[0]), 3), "j=1", "%.2e" % exp(terms[1]),
          "| sum j>=2: %.3e" % s2, "(log_n %.2f)" % (log(s2) / ln_n), "largest j>=2:",
          [(j, "%.1e" % exp(terms[j])) for j in top if j >= 2][:3])

print("C. TREE table (Section 287), independent enumeration")
for name, mk in (('chain', chain), ('balanced', balanced), ('drop3', lambda k: drop3(range(k)))):
    for k, L2s in ((5, (3, 4)), (6, (3, 4, 5))):
        for L2 in L2s:
            if name == 'chain' and (k, L2) in ((6, 3), (6, 4)): continue
            en, nl = share(mk(k), k, L2, ps)
            print(" ", name, k, L2, [round(x, 3) for x in en], "erring gates at Y:", nl)

print("D. UNC / OR-chain (Section 288)")
def nofull(L, p):   # P[no vertex of G(L, p) has all its L-1 edges present], inclusion-exclusion
    return sum((-1)**s * comb(L, s) * p**(comb(L, 2) - comb(L - s, 2)) for s in range(L + 1))
def orclosed(L2, p):
    return ((1-p)**L2 + L2 * p * (1-p)**(L2-1)) * nofull(L2, p)
for k, L2 in [(5, 3), (5, 4), (6, 5)]:
    en, nl = share(orchain(k), k, L2, ps, cond=False)
    enc, _ = share(orchain(k), k, L2, ps)
    print("  OR-chain k", k, "L2", L2, "enum (uncond.)", [round(x, 4) for x in en], "cond.", [round(x, 3) for x in enc])
    print("     auditor closed form P[Bin(L2,p)<=1]*P[no full vertex]", [round(orclosed(L2, p), 4) for p in ps],
          "| text exp(-C(L2,2)p^3)", [round(exp(-comb(L2, 2) * p**3), 4) for p in ps])
for k, p in ((44, 0.145), (177, 0.139), (710, 0.137)):
    L2 = k // 2
    b = (1-p)**L2 + L2 * p * (1-p)**(L2-1)
    print("  k", k, "L2", L2, "p", p, "closed form %.3e" % b, "text %.3e" % exp(-comb(L2, 2) * p**3))
