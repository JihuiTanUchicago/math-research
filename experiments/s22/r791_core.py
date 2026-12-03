# Round 791: sound core for R183 / full-check verdicts: the term-structure literals of every nonzero off-diagonal entry
# and of every SDR entry (r781_binom.entries). Any pattern agreeing with these literals has identical nonzero equations
# and SDR entries; entries that are identically zero here may become extra equations, which only shrinks the solution set.
# The variable set may grow, but extra variables appear only in the extra equations, so infeasibility is preserved.
from r781_binom import entries
def full_core(H, q, circ, pat, sdr, others, r):
    syms, offd, need = entries(H, q, circ, pat, sdr, others, r)
    core = {}
    for e, lit in offd:
        if e != 0: core.update(lit)
    for e, lit in need: core.update(lit)
    return core
if __name__ == '__main__':
    import pickle, sys, random
    from r790_split import rule
    for fn in sys.argv[1:]:
        t = pickle.load(open(fn, 'rb')); H, q, circ, pat, sdr, r = t[:6]; others = t[6] if len(t) > 6 else {}
        c = full_core(H, q, circ, pat, sdr, others, r); print(fn, 'core', len(c), 'of', len(pat), flush=True)
        bad = 0
        for _ in range(20):
            p2 = {k: random.randint(0, 1) for k in pat}; p2.update(c)
            if not rule(H, q, circ, p2, sdr, others, r)[0]: bad += 1
        print('  completions not decided by R183:', bad, 'of 20', flush=True)
