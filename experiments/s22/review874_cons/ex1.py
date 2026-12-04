import sys; sys.path.insert(0,'/tmp/revcons')
from rule import *
cells=[(0,0,0),(0,1,1),(1,2,0),(1,3,2),(2,2,1),(2,4,3),(3,0,2),(3,5,4)]
d=4
print('linear',linear_ok(cells),'conn',connected(cells),'pim',has_pim(cells,d),'tight',tight_fast(cells))
n=0;k=0
for sol in patterns(cells,d,10**6):
    n+=1
    info=analyse(cells,d,sol)
    if any(f[0]=='killer' for f in info['flags']):
        k+=1
        if k<=2: print(sol['type'],{v:sorted(s) for v,s in sol['b'].items()},{v:sorted(s) for v,s in sol['c'].items()},info['flags'],info['allok'])
        # check that the 'free' o choice matters: does the PIM force o's pick?
print('patterns',n,'killer patterns',k)
