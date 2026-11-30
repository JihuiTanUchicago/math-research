import sys,os,time,collections
which=sys.argv[1]; w=int(sys.argv[2]); budget=float(sys.argv[3]); start=int(sys.argv[4]) if len(sys.argv)>4 else 0
sys.argv=['x']
if which=='detK2':
    src=open('r232.py').read().split("t0=time.time(); res=[]")[0]; exec(src)       # builds insts
elif which=='slice':
    src=open('r232.py').read().split("n=12; T0=")[0]; exec(src)
    n=9; T0=det(0); K3=[tuple(map(int,l.split())) for l in open('r229_det3_killers.txt').read().strip().split('\n')]
    def conv(newforms):
        NB=complete(newforms,n); inv=invert(NB,n); img=[{1<<j for j in range(n) if inv[v]>>j&1} for v in range(n)]; Tn=set()
        for mono in T0:
            P={0}
            for v in range(n):
                if mono>>v&1: P=pm(P,img[v])
            Tn^=P
        return sorted(Tn)
    insts=[]
    for k in K3:
        S=sorted(span(list(k)))[1:]; seen=set()
        for l2 in S:
            for l1 in S:
                for m1 in S:
                    if len(span([l1,m1,l2]))!=8: continue
                    key=(l2,frozenset(span([l1,m1])))
                    if key in seen: continue
                    seen.add(key); insts.append((n,[0,1,2,-2,-2,-2],conv([l1,m1,l2])))
elif which=='detdet':
    src=open('r230.py').read().split("a,b,w,W,budget,start=")[0]; exec(src)
    insts=[]
    for a,b in (('i','i'),('i','ii'),('i','iii'),('ii','ii'),('ii','iii'),('iii','iii'),('iv','i'),('iv','ii'),('iv','iii'),('iv','iv')):
        reps=orbit_reps('S' if a=='iv' else 'GL','S' if b=='iv' else 'GL'); Fm=kil(a,0)+kil(b,9)
        insts+=[inst(Fm,c) for c in reps]
exec(open('r240.py').read().split("\nif __name__=='__main__'")[0])
t0=time.time(); st=collections.Counter(); bad=[]; big=0; tot=0; last=start
for i,(nn,slots,T) in enumerate(insts):
    if i<start or i%2!=w: continue
    if time.time()-t0>budget: break
    r,c=check(nn,slots,T,'%s%d'%(which,w),60); last=i
    key=r if c is None else ('VERIFIED' if c.startswith('VERIFIED') else 'CHECK FAILED')
    st[key]+=1
    if key!='VERIFIED': bad.append((i,r,c))
    try:
        sz=os.path.getsize('sat/v%s%d.prf'%(which,w)); big=max(big,sz); tot+=sz
    except OSError: pass
print(which,'worker',w,'instances total',len(insts),'last index',last,dict(st),'| proof bytes total',tot,'largest',big,'| problems',bad[:3],'%.0fs'%(time.time()-t0),flush=True)
