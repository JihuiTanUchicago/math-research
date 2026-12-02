# Round 706: positive control for r706_case2.py: tight all-pairs supports WITH a perfect induced matching are full
# over every field (monomial restriction), so the test must report 'not all [1]'.
import itertools, random, sys
import r663_claw as R
from r683_pim import twosat
from r666_lin import tight_lp
from r707_prop import cases_of, propagate, Contra
def run(H):
    alive = 0
    for O in cases_of(H):
        try: propagate(H, O); alive += 1
        except Contra: pass
    return 0, alive == 0, alive
exec(open('r705_dn.py').read().split('st = Counter()')[0].split('NC = int')[0])
NC = int(sys.argv[1]); ND = NC // 2
src = open('r705_dn.py').read()
grp = lambda x: x // 2
exec(src[src.index('def matchings'):src.index('st = Counter()')].replace('range(NC)', f'range({NC})'))
rng = random.Random(1); hits = 0; tested = 0
Ms = list(Ms); rng.shuffle(Ms)
for mb in Ms:
    for mc in rng.sample(Ms, min(30, len(Ms))):
        if set(map(frozenset, mb)) & set(map(frozenset, mc)): continue
        lb, lc = labels(mb), labels(mc); H = [(grp(x), lb[x], lc[x]) for x in range(NC)]
        if not twosat(H, ND) or not tight_lp(H): continue
        n, ok, bad = run(H); tested += 1; hits += (not ok)
        if tested >= int(sys.argv[2]): break
    if tested >= int(sys.argv[2]): break
print('PIM supports tested', tested, 'reported full (some case ideal != [1])', hits)
