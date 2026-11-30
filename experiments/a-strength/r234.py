import itertools,collections,sys,time,os
src=open('r229.py').read(); head,_=src.split("if __name__=='__main__':"); exec(head)
n=20; C5=[(i,(i+1)%5) for i in range(5)]
T0={(1<<e)|(1<<(10+v))|(1<<(10+w)) for e,(v,w) in enumerate(C5)}|{(1<<(5+e))|(1<<(15+v))|(1<<(15+w)) for e,(v,w) in enumerate(C5)}
F=[(1<<e)|(1<<(5+e)) for e in range(5)]+[(1<<(10+v))|(1<<(15+v)) for v in range(5)]   # X_e (0..4), U_v (5..9)
NB=complete(F,n); inv=invert(NB,n); img=[{1<<j for j in range(n) if inv[v]>>j&1} for v in range(n)]
T=set()
for mono in T0:
    P={0}
    for v in range(n):
        if mono>>v&1: P=pm(P,img[v])
    T^=P
T=sorted(T); assert all(t&1023 for t in T)
def pmatch(items):
    if not items: yield []; return
    a=items[0]
    for i in range(1,len(items)):
        for m in pmatch(items[1:i]+items[i+1:]): yield [(a,items[i])]+m
w=int(sys.argv[1]); tl=float(sys.argv[2]); budget=float(sys.argv[3]); t0=time.time()
M=list(pmatch(list(range(10))))
# order: X-U bijections first
key=lambda m: -sum(1 for a,b in m if (a<5)!=(b<5))
M.sort(key=key); st=collections.Counter(); sat=[]; done=0
for i,m in enumerate(M):
    if i%2!=w: continue
    if time.time()-t0>budget: break
    r=batchN([(n,[x for p in m for x in p],T)],'r234_%d'%w,tl,10); st[r[0] if r else 'none']+=1; done+=1
    if r and r[0]=='s SATISFIABLE': sat.append(m)
print('2 C5, diagonal killer <x_e + x\'_e, u_v + u\'_v>, 5 pairs, matchings of the 10 forms: worker',w,'done',done,'of',len(M[w::2]),dict(st),'SAT',sat[:3],'%.0fs'%(time.time()-t0))
