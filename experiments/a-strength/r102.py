import random, itertools, time, sys, collections
exec(open('r98.py').read().split("\nif __name__=='__main__':")[0])
n=7; monos=[sum(1<<i for i in c) for c in itertools.combinations(range(n),4)]
def M(*v): return sum(1<<(i-1) for i in v)
fam={'m1234 + m4567 (share 1 var)':{M(1,2,3,4),M(4,5,6,7)},
     'm1234 + m3456 + m1567':{M(1,2,3,4),M(3,4,5,6),M(1,5,6,7)},
     'x7 * dual-type: m1237+m4567? ':{M(1,2,3,7),M(4,5,6,7)},
     'm1234+m1256+m3456+m1357':{M(1,2,3,4),M(1,2,5,6),M(3,4,5,6),M(1,3,5,7)},
     'generic G2-type 4-form (complement of 123+145+167+246+257+347+356)':{(127)^M(*t) for t in [(1,2,3),(1,4,5),(1,6,7),(2,4,6),(2,5,7),(3,4,7),(3,5,6)]}}
t0=time.time()
for name,Q in fam.items():
    st,dec,dt,last=sigma_sat(Q,n,1,60,'n7'); print('%-70s t=1: %s %.1fs'%(name,st,dt),flush=True)
    if dec: print('     (',show(dec[0][0],n),')*(',show(dec[0][1],n),')')
rng=random.Random(7); res=collections.Counter(); bad=[]
while time.time()-t0<200:
    Q={m for m in monos if rng.random()<0.5}
    if not Q: continue
    st,dec,dt,last=sigma_sat(Q,n,1,40,'n7'); res[st]+=1
    if st!='s SATISFIABLE': bad.append((st,sorted(Q)))
print('random quartics in 7 variables, t = 1:',dict(res)); print('non-products found:',len(bad))
import json; json.dump(bad,open('r102_bad.json','w'))
