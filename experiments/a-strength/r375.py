# r375.py (round 361): perfect tiles modulo N = 2 + 3m by MaxSAT (RC2); see r374.py for the definition.
import sys,time
from pysat.formula import WCNF
from pysat.examples.rc2 import RC2
def tile(lam,N):
    m=(N-2)//3; fam=[]
    for t in range(1,N):
        S=frozenset(((lam-1)*t%N,lam*t%N,(lam+1)*t%N)); Zs=frozenset((lam*t%N,(1-lam)*t%N,(-lam*t)%N))
        if len(S)==3 and 0 not in S: fam.append(('S',t,S))
        if len(Zs)==3 and 0 not in Zs: fam.append(('Z',t,Zs))
    w=WCNF()
    for i in range(len(fam)): w.append([i+1],weight=1)
    by={}
    for i,f in enumerate(fam):
        for r in f[2]: by.setdefault(r,[]).append(i+1)
    for r,L in by.items():
        for i in range(len(L)):
            for j in range(i+1,len(L)): w.append([-L[i],-L[j]])
    mod=RC2(w).compute(); ch=[fam[i-1] for i in mod if i>0]
    return m,ch
lam=int(sys.argv[1]); t0=time.time()
for N in range(5,int(sys.argv[2]),3):
    m,ch=tile(lam,N)
    if len(ch)>=m:
        ch=ch[:m]; used={0}.union(*[f[2] for f in ch]); gam=[a for a in range(N) if a not in used][0]
        print('lambda',lam,'N',N,'m',m,'PERFECT coefficient %.5f'%((1+m)/N),'gamma',gam,'spokes',' '.join(f[0]+str(f[1]) for f in ch),flush=True)
    else: print('lambda',lam,'N',N,'m',m,'max triples',len(ch),flush=True)
    if time.time()-t0>240: break
