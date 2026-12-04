import sys, itertools
sys.path.insert(0, '/tmp/revks')
from ks import analyse
from rule import is_pim, tight_fast
cells = [(0,0,0),(0,1,1),(1,2,0),(1,3,2),(2,2,1),(2,4,3),(3,0,2),(3,5,4)]
fs = frozenset
sol = {'b': {0: fs([0]), 1: fs([0]), 2: fs([1]), 3: fs([0,1]), 4: fs([2]), 5: fs([3])},
       'c': {0: fs([0,1]), 1: fs([1]), 2: fs([0]), 3: fs([2]), 4: fs([3])},
       'S': {0: fs([0]), 1: fs([0,1]), 2: fs([1,2]), 3: fs([0,3])},
       'type': {0: 'b', 1: 'R2', 2: 'R2', 3: 'R2'}}
print('tight', tight_fast(cells))
info = analyse(cells, 4, sol)
print(info['flags']); print('allok', info['allok'], 'failing', info['failing'], 'ctrl(opposite o fails)', info['ctrl'])
for oc in (0, 1):
    picks = [oc, 3, 5, 7]
    print('o picks', cells[oc], 'rule picks', [cells[z] for z in picks[1:]], 'PIM', is_pim(cells, picks))
