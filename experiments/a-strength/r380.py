# r380.py (round 363): tiles from affine images of the six-row set of the joint two-product gadget (lambda = 3):
# R = {0, 3, 3/2, -3/2, -9/2, -17/8}; 8R = {0, 24, 12, -12, -36, -17}.  Find k affine images t*8R + s (integers) whose
# 6k elements are pairwise distinct modulo N = 6k (then they tile Z by translation by N).  MaxSAT (RC2).
import sys,time
from pysat.formula import WCNF
from pysat.examples.rc2 import RC2
R8=[0,24,12,-12,-36,-17]
for N in range(6,61,6):
    fam=[]; seen=set()
    for t in range(1,N):
        for s in range(N):
            S=frozenset((t*r+s)%N for r in R8)
            if len(S)==6 and S not in seen: seen.add(S); fam.append((t,s,S))
    w=WCNF()
    for i in range(len(fam)): w.append([i+1],weight=1)
    by={}
    for i,f in enumerate(fam):
        for r in f[2]: by.setdefault(r,[]).append(i+1)
    for r,L in by.items():
        for i in range(len(L)):
            for j in range(i+1,len(L)): w.append([-L[i],-L[j]])
    t0=time.time(); m=RC2(w).compute(); ch=[fam[i-1] for i in m if i>0]
    print('N',N,'sets available',len(fam),'max disjoint',len(ch),'of',N//6,'PERFECT' if len(ch)==N//6 else '','(t,s):',[(f[0],f[1]) for f in ch][:12],'%.0fs'%(time.time()-t0),flush=True)
    if len(ch)==N//6 and N>=12: break
