import time, itertools
from r229_q import Q_at_least, nu_p
E={c:1 for c in itertools.product(range(2),repeat=3) if sum(c)%2==0}
for p in (2,3):
    print('E3 p',p,'nu^(p)_f',[nu_p(list(E),f,p) for f in range(3)],'nu',nu_p(list(E),0,2))
    for q in (1,2):
        t=time.time(); print('  Q>=',q,Q_at_least(E,(2,2,2),q,p),'%.1fs'%(time.time()-t),flush=True)
import random; random.seed(5)
cells=[c for c in itertools.product(range(3),repeat=3) if random.random()<0.3]; T={c:1 for c in cells}
b=min(nu_p(cells,f,3) for f in range(3)); print('rand bound',b,len(cells))
for q in (2,3):
    t=time.time(); print('  Q>=',q,Q_at_least(T,(3,3,3),q,3),'%.1fs'%(time.time()-t),flush=True)
