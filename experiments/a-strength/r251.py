import sys,itertools,collections,random
exec(open('r247.py').read().split("\nif __name__=='__main__'")[0])
rd=lambda fn:[tuple(map(int,l.split())) for l in open(fn).read().strip().split('\n')]
n=10; C5=[(i,(i+1)%5) for i in range(5)]
T0={(1<<e)|(1<<(5+v_))|(1<<(5+w)) for e,(v_,w) in enumerate(C5)}
def reduced(C):
    """independent subset N of span(C) (as polys) and d = number of relations"""
    monos={}; enc=lambda s: sum(1<<monos.setdefault(q,len(monos)) for q in s)
    basis={}; N=[]
    for c in C:
        v=enc(c)
        while v:
            h=v.bit_length()-1
            if h in basis: v^=basis[h]
            else: basis[h]=v; N.append(c); break
    return N,len(C)-len(N)
def maxrank(N):
    m=len(N)
    if m<2: return 0
    idx=[(i,j) for i in range(m) for j in range(i+1,m)]; monos={}
    enc=lambda s: sum(1<<monos.setdefault(q,len(monos)) for q in s)
    ok,null,_=solve_aff([enc(pm(N[i],N[j])) for i,j in idx],0); best=0
    for c in range(1<<len(null)):
        code=0
        for k in range(len(null)):
            if c>>k&1: code^=null[k]
        M=[0]*m
        for k,(i,j) in enumerate(idx):
            if code>>k&1: M[i]|=1<<j; M[j]|=1<<i
        best=max(best,rank(M))
        if best>=m-(m&1): break
    return best
# note: a greedy independent subset spans the same space as a basis-changed N; products' solution space max rank is basis independent
k3=collections.Counter()
for k in rd('r242_C5_k3.txt'):
    N,d=reduced(forced(T0,n,list(k))); k3[(d,maxrank(N))]+=1
print('dim-3 killers (d, max rank of pi_1):',sorted(k3.items()))
K5=rd('r251_C5_k5.txt'); k5=collections.Counter()
import time; t0=time.time(); done=0
for k in K5:
    N,d=reduced(forced(T0,n,list(k))); mr=maxrank(N); k5[(d,len(N)-mr)]+=1; done+=1
    if time.time()-t0>420: break
print('dim-5 killers processed',done,'of',len(K5))
print('(d2 = vanishing forced quadrics, corank of best pi_N): count')
for key,v in sorted(k5.items()): print('  ',key,v)
