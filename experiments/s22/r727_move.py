# Round 727: concrete radius-0 move for C713. Solution (cases, zero pattern z, SDR). For a rank-2 group p on {i, j}
# with SDR index i: set p to rank 1 at i of type t (b: zero the j-coordinate of both b-vectors of p; c: of both
# c-vectors), keep every other coordinate status and every other group's case; check the four rules (by SAT with
# everything fixed). Also the variant at index j (if SDR can be adjusted) via re-solving the SDR only.
import sys, random, time
from collections import Counter
from r666_lin import tight_lp
from r723_fast import twosat_fast
from r725_red import reduced_model
exec(open('r725_local.py').read().split('st = Counter()')[0].split('from r725_red import reduced_model')[1])
st = Counter(); t0 = time.time()
while time.time() - t0 < T:
    mb, mc = rand_matching(0.7), rand_matching(0.7)
    if set(map(frozenset, mb)) & set(map(frozenset, mc)): continue
    lb, lc = labels(mb), labels(mc); H = [(grp(x), lb[x], lc[x]) for x in range(n)]
    if not connected(H) or not twosat_fast(H, d) or not tight_lp(H): continue
    r = reduced_model(H, need_r2=True, want_z=True)
    if r is None: continue
    cases, opts, z, sdr = r
    r2g = [p for p in range(d) if len(opts[cases[p]][0]) == 2]
    any_conc = False; any_free = False
    for p in r2g:
        S = sorted(opts[cases[p]][0]); i = sdr[p]; j = S[0] if S[1] == i else S[1]
        G = [x for x in H if x[0] == p]
        conc = False
        for idx, oth in ((i, j), (j, i)):
            for t in 'bc':
                k = next(k for k, o in enumerate(opts) if o[0] == frozenset([idx]) and o[1] == t)
                za = dict(z)
                for x in G:
                    if t == 'b': za[('b', x[1], oth)] = False
                    else: za[('c', x[2], oth)] = False
                fix = {q: cases[q] for q in range(d) if q != p}; fix[p] = k
                if reduced_model(H, fix=fix, zassign=za) is not None: conc = True
        fixo = {q: cases[q] for q in range(d) if q != p}
        free = reduced_model(H, fix=fixo, force=(p, [k for k, o in enumerate(opts) if len(o[0]) == 1])) is not None
        st[('per rank-2 group: concrete move', conc, 'radius-0 re-solve', free)] += 1
        any_conc |= conc; any_free |= free
    st[('per solution: some concrete move', any_conc, 'some radius-0', any_free)] += 1
print('d', d, 'STATS', dict(sorted(st.items(), key=str)))
