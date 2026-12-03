# Round 735: the pairing-free subsystem (case zeroing + diagonal carrier + SDR). Without pairing, a coordinate can be
# nonzero unless a case forces it to zero, so the subsystem is: choose cases (S_p, type) and an SDR such that for each
# p and i in S_p some cell x of G_p has i allowed for its b-value and its c-value, where a value's coordinate i is
# forbidden iff some group containing a cell with that value zeroes that factor (rank 2, or type b for b-values / type
# c for c-values) and i is not in that group's support. Restricted to all-rank-1 cases this is a pure TYPE problem:
# give each group a type so that every group p has a cell whose b-partner's group is of type c (or absent) and whose
# c-partner's group is of type b (or absent).  Compare: SAT pairing-free (r724_fam off=offdiag,outdiag,rank2), the type
# problem (brute force over 2^d types), and PIM.
import sys, random, time, itertools
from collections import Counter
from r666_lin import tight_lp
from r723_fast import twosat_fast
from r724_fam import sat_full_pattern_fast
exec(open('r733_rand.py').read().split('st = Counter()')[0].split('import sys, random, time')[1].split('from r723_fast import twosat_fast')[1])
def type_problem(H):
    G = [[x for x in H if x[0] == p] for p in range(d)]
    bp = {x: next((z for z in H if z != x and z[1] == x[1]), None) for x in H}
    cp = {x: next((z for z in H if z != x and z[2] == x[2]), None) for x in H}
    for ty in itertools.product('bc', repeat=d):
        if all(any((bp[x] is None or ty[bp[x][0]] == 'c') and (cp[x] is None or ty[cp[x][0]] == 'b') for x in G[p]) for p in range(d)):
            return True
    return False
st = Counter(); t0 = time.time()
while time.time() - t0 < T:
    mb, mc = rand_matching(0.75), rand_matching(0.75)
    if set(map(frozenset, mb)) & set(map(frozenset, mc)): continue
    lb, lc = labels(mb), labels(mc); H = [(grp(x), lb[x], lc[x]) for x in range(n)]
    if not connected(H) or not tight_lp(H): continue
    pim = twosat_fast(H, d)
    pf = sat_full_pattern_fast(H, off=('offdiag', 'outdiag', 'rank2'))
    tp = type_problem(H)
    st[('PIM', pim, 'pairing-free SAT', pf, 'type problem', tp)] += 1
print('d', d, 'STATS', dict(sorted(st.items(), key=str)))
