import itertools,collections,sys,time,os
src=open('r229.py').read(); head,_=src.split("if __name__=='__main__':"); exec(head)
exec(open('r219.py').read().split("if __name__")[0])
n=20; C5=[(i,(i+1)%5) for i in range(5)]
T0={(1<<e)|(1<<(10+v))|(1<<(10+w)) for e,(v,w) in enumerate(C5)}|{(1<<(5+e))|(1<<(15+v))|(1<<(15+w)) for e,(v,w) in enumerate(C5)}
SH={'223':[1<<10,1<<12,1<<15,1<<17,(1<<3)|(1<<8),(1<<13)|(1<<18),(1<<14)|(1<<19)],
    'diag':[(1<<e)|(1<<(5+e)) for e in range(5)]+[(1<<(10+v))|(1<<(15+v)) for v in range(5)]}
name=sys.argv[1]; w=int(sys.argv[2]); budget=float(sys.argv[3]); START=int(sys.argv[4]) if len(sys.argv)>4 else 0; Fm=SH[name]; nf=len(Fm)
NB=complete(Fm,n); inv=invert(NB,n); img=[{1<<j for j in range(n) if inv[v]>>j&1} for v in range(n)]
T=set()
for mono in T0:
    P={0}
    for v in range(n):
        if mono>>v&1: P=pm(P,img[v])
    T^=P
T=sorted(T)
lab=['X' if (NB[j]&1023) else 'U' for j in range(n)]       # new variable j is the form NB[j]: X-type iff supported on x-variables
assert all((NB[j]&1023==0) or (NB[j]>>10==0) for j in range(n))
XU=F(('X','U')); UU=F(('U',)); XX=F(('X',))
own=lambda f: XU if lab[f]=='U' else UU
ftypes=[(a,b) for a,b in itertools.combinations_with_replacement([XU,UU,XX],2)]
t0=time.time(); st=collections.Counter(); sat=[]; cnt=0; tag=os.getpid()
for i,a in enumerate(arrangements(list(range(nf)),5)):
    if i%2!=w or i<START: continue
    if time.time()-t0>budget: st['not run']+=1; continue
    pairs=[(a[2*k],a[2*k+1]) for k in range(5)]
    opts=[]
    for (p,q) in pairs:
        if p>=0 and q>=0: opts.append([(own(p),own(q))])
        elif p>=0: opts.append([(own(p),c) for c in (None,UU,XU,XX)])
        else: opts.append(ftypes)
    for ch in itertools.product(*opts):
        cls=[c for pr in ch for c in pr]
        encode(n,lab,a,cls,T,'sat/g%d.cnf'%tag); r,_=solve('sat/g%d.cnf'%tag,20); st[r]+=1; cnt+=1
        if r=='s SATISFIABLE': sat.append((a,[tuple(sorted(c)) if c else None for c in cls]))
print('2 C5 shape',name,'graded (X,U), 5 pairs, worker',w,'instances',cnt,dict(st),'SAT',sat[:2],'%.0fs'%(time.time()-t0),flush=True)
