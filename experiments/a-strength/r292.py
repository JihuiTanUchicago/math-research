import sys,json,time,os,collections,subprocess,random,itertools
exec(open('r251.py').read().split("k3=collections.Counter()")[0])
exec("def conv"+open('r246.py').read().split("def conv")[1].split("def solve_aff")[0])
exec(open('r217.py').read().split("def matchings")[0].split("import sys,itertools,subprocess,collections,time")[1])
v=lambda *a: sum(1<<i for i in a)
R3=[[v(0),v(7),v(9)],[v(0,5),v(7),v(9)],[v(0,5,6),v(7),v(9)],[v(5),v(6),v(8)],[v(5),v(6,7),v(8)]]
t0=time.time()
# control: C5 on the cover killer with 3 single-form pairs
Tc=sorted(conv(T0,n,list(R3[3])))
print('control: C5, cover killer, three single-form pairs (cdcl6):',batchN([(10,[0,-1,1,-1,2,-1],Tc)],'r292c',20,6),'| two pairs only (must be UNSAT):',batchN([(10,[0,-1,1,2,-1,-1],Tc)],'r292c2',20,6)[:1],flush=True)
T20=set(T0)|{t<<10 for t in T0}
def rank6(B):
    A=list(B); rk=0
    for c in range(6):
        p=next((r for r in range(rk,6) if A[r]>>c&1),None)
        if p is None: continue
        A[rk],A[p]=A[p],A[rk]
        for r in range(6):
            if r!=rk and A[r]>>c&1: A[r]^=A[rk]
        rk+=1
    return rk
def darb6(M):
    def b(x,y):
        r=0
        for i in range(6):
            if x>>i&1: r^=M[i]
        return bin(r&y).count('1')&1
    vs=[]
    for _ in range(3):
        ok=[x for x in range(1,64) if all(not b(x,w) for w in vs)]
        e1=next(x for x in ok if any(b(x,y) for y in ok)); e2=next(y for y in ok if b(e1,y)); vs+=[e1,e2]
    return vs
def inst(i,j,B):
    g=list(R3[i])+[z<<10 for z in R3[j]]; V=darb6(B); F=[]
    for r in V:
        f=0
        for k in range(6):
            if r>>k&1: f^=g[k]
        F.append(f)
    NB=complete(F,20); inv=invert(NB,20); img=[{1<<q for q in range(20) if inv[w]>>q&1} for w in range(20)]; T=set()
    for mono in T20:
        P={0}
        for w in range(20):
            if mono>>w&1: P=pm(P,img[w])
        T^=P
    return (20,[0,1,2,3,4,5,-1,-1,-1,-1],sorted(T))
def mk(pairs):
    B=[0]*6
    for a,b in pairs: B[a]|=1<<b; B[b]|=1<<a
    return B
random.seed(292); Bs=[mk([(0,3),(1,4),(2,5)])]
while len(Bs)<4:
    B=[0]*6
    for a in range(6):
        for b in range(a+1,6):
            if random.random()<0.5: B[a]|=1<<b; B[b]|=1<<a
    if rank6(B)==6: Bs.append(B)
jobs=[(i,j,B) for (i,j) in ((3,3),(0,3),(0,0)) for B in Bs]
insts=[inst(*jb) for jb in jobs]; print('instances built',len(insts),'| t=%.0f'%(time.time()-t0),flush=True)
half=len(insts)//2
import threading
res=[None,None]
def run(k,part): res[k]=batchN(part,'r292_%d'%k,60,10)
th=[threading.Thread(target=run,args=(0,insts[:half])),threading.Thread(target=run,args=(1,insts[half:]))]
[x.start() for x in th]; [x.join() for x in th]
allr=res[0]+res[1]
for (i,j,B),r in zip(jobs,allr): print('  pair',(i,j),'B',[(a,b) for a in range(6) for b in range(a+1,6) if B[a]>>b&1],'->',r)
print('verdicts:',dict(collections.Counter(allr)),'| t=%.0f'%(time.time()-t0))
