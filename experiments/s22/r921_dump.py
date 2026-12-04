# Round 921: dump cases to r921_cases.pkl.
# Round 920: acyclic hard codimension-one cases with two cells per group, from the d = 5 census (r722_out/data.pkl).
import sys, time, pickle, itertools
from collections import Counter
import numpy as np
sys.path.insert(0,'review866')
from pat import support, linear_ok, connected, has_pim, tight
import r663_claw as R
from r698_pure import model
d=5; T0=time.time(); LIM=float(sys.argv[1])
Ms,reps=pickle.load(open('r722_out/data.pkl','rb'))
def acyclic(cells):
    par={}
    def f(x):
        while par.setdefault(x,x)!=x: x=par[x]
        return x
    for c in cells:
        a,b=f(('b',c[1])),f(('c',c[2]))
        if a==b: return False
        par[a]=b
    return True
st=Counter(); done=False; CASES=[]
for orb in range(len(reps)):
    mb=[tuple(e) for e in reps[orb]]
    for mcs in Ms:
        if time.time()-T0>LIM: done=True; break
        cells=support(d,mb,[tuple(e) for e in mcs])
        if not linear_ok(cells) or not connected(cells) or has_pim(cells,d) or not acyclic(cells): continue
        if not tight(cells): continue
        H,dims=R.relabel(cells); nu=R.nuind(H); st[('nu',nu)]+=1
        if st[('nu',nu)]%500==0: print('progress',dict(st),round(time.time()-T0),flush=True)
        if nu!=d-1: continue
        out=model(dims,H,nu)
        if out is None: st['no restriction of size nu (?)']+=1; continue
        A,B,C=out
        if any(not A[:,p].any() for p in range(d)): st['found restriction has zero A-column']+=1; continue
        st['hard (this restriction)']+=1
        kap=next(v for v in itertools.product((0,1),repeat=d) if any(v) and not ((A@np.array(v))%2).any())
        dele=[p for p in range(d) if model(dims,[x for x in H if x[0]!=p],nu) is not None]
        sk=[p for p in range(d) if kap[p]]
        st[('deletable exists',bool(dele))]+=1
        st[('deletable in supp kappa',bool(set(dele)&set(sk)))]+=1
        st[('|supp kappa|',len(sk),'#deletable',len(dele))]+=1
        CASES.append((H,dims,A,B,C,kap,dele))
        pickle.dump(CASES,open('r921_cases.pkl','wb'))
    if done: break
print('orbits reached',orb,'time',round(time.time()-T0)); [print(v,k) for k,v in sorted(st.items(),key=lambda t:str(t[0]))]
