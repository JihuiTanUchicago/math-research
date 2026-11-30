import itertools,collections,sys,time,os
src=open('r229.py').read(); head,_=src.split("if __name__=='__main__':"); exec(head)
n=20; C5=[(i,(i+1)%5) for i in range(5)]
T0={(1<<e)|(1<<(10+v))|(1<<(10+w)) for e,(v,w) in enumerate(C5)}|{(1<<(5+e))|(1<<(15+v))|(1<<(15+w)) for e,(v,w) in enumerate(C5)}
# shape (2,2,3): u0,u2 | u0',u2' | x34+x34', u3+u3', u4+u4'
F=[1<<10,1<<12,1<<15,1<<17,(1<<3)|(1<<8),(1<<13)|(1<<18),(1<<14)|(1<<19)]
NB=complete(F,n); inv=invert(NB,n); img=[{1<<j for j in range(n) if inv[v]>>j&1} for v in range(n)]
T=set()
for mono in T0:
    P={0}
    for v in range(n):
        if mono>>v&1: P=pm(P,img[v])
    T^=P
T=sorted(T); assert all(t&127 for t in T)
w=int(sys.argv[1]); tl=float(sys.argv[2]); budget=float(sys.argv[3]); t0=time.time()
A=list(arrangements(list(range(7)),5)); st=collections.Counter(); sat=[]; done=0
for i,a in enumerate(A):
    if i%2!=w: continue
    if time.time()-t0>budget: break
    r=batchN([(n,a,T)],'r235_%d'%w,tl,10); st[r[0] if r else 'none']+=1; done+=1
    if r and r[0]=='s SATISFIABLE': sat.append(a)
print('2 C5, killer shape (2,2,3) <u0,u2,u0\',u2\', x34+x34\', u3+u3\', u4+u4\'>, 5 pairs, placements: worker',w,'done',done,'of',len(A[w::2]),dict(st),'SAT',sat[:3],'%.0fs'%(time.time()-t0))
