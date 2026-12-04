import sys
sys.path.insert(0, '/tmp/revks')
from ks import analyse
from rule import patterns
cells = [(0,0,0),(0,1,1),(1,2,0),(1,3,2),(2,2,1),(2,4,3),(3,0,2),(3,5,4)]
from collections import Counter
st = Counter()
for sol in patterns(cells, 4, 10**7):
    st['pats'] += 1
    info = analyse(cells, 4, sol); fl = [f[0] for f in info['flags']]
    for f in set(fl): st[f] += 1
    if 'killer' in fl:
        st['fail'] += (not info['allok'])
        if info['ctrl']: st['ctrl_oppfails'] += 1
print(dict(st))
