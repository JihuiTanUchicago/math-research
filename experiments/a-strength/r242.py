import sys,os,time,collections
w=int(sys.argv[1]); budget=float(sys.argv[2]); start=int(sys.argv[3]) if len(sys.argv)>3 else 0
sys.argv=['x']
src=open('r232.py').read().split("n=12; T0=")[0]; exec(src)       # r229 helpers + mat4, darboux4
exec(open('r240.py').read().split("\nif __name__=='__main__'")[0])
n=10; C5=[(i,(i+1)%5) for i in range(5)]
T0={(1<<e)|(1<<(5+v))|(1<<(5+w)) for e,(v,w) in enumerate(C5)}
def conv(newforms):
    NB=complete(newforms,n); inv=invert(NB,n); img=[{1<<j for j in range(n) if inv[v]>>j&1} for v in range(n)]; Tn=set()
    for mono in T0:
        P={0}
        for v in range(n):
            if mono>>v&1: P=pm(P,img[v])
        Tn^=P
    return sorted(Tn)
# dihedral group on variables: vertex i -> s*i + t ; edge (i,i+1) -> corresponding edge
eidx={frozenset(e):k for k,e in enumerate(C5)}
perms=[]
for sg in (1,-1):
    for t in range(5):
        pv=[(sg*i+t)%5 for i in range(5)]; p=[0]*10
        for k,(a,b) in enumerate(C5): p[k]=eidx[frozenset((pv[a],pv[b]))]
        for i in range(5): p[5+i]=5+pv[i]
        assert {sum(1<<p[v] for v in range(10) if m>>v&1) for m in T0}==T0
        perms.append(p)
act=lambda m,p: sum(1<<p[v] for v in range(10) if m>>v&1)
def reps(fn):
    K=[tuple(map(int,l.split())) for l in open(fn).read().strip().split('\n')]; seen={}; 
    for r in K:
        S=frozenset(span(list(r))); key=min(tuple(sorted(act(x,p) for x in S)) for p in perms)
        seen.setdefault(key,r)
    return len(K),list(seen.values())
insts=[]
n3,R3=reps('r242_C5_k3.txt'); n4,R4=reps('r242_C5_k4.txt')
for k in R3:
    S=sorted(span(list(k)))[1:]; seen=set()
    for l2 in S:
        for l1 in S:
            for m1 in S:
                if len(span([l1,m1,l2]))!=8: continue
                key=(l2,frozenset(span([l1,m1])))
                if key in seen: continue
                seen.add(key); insts.append((n,[0,1,2,-1],conv([l1,m1,l2])))
n3i=len(insts)
forms4=[c for c in range(64) if rank(mat4(c))==4]
t0=time.time(); st=collections.Counter(); bad=[]; big=0; nontriv=0; last=start; total=n3i+len(R4)*28
def gen4(j):
    k=R4[j//28]; c=forms4[j%28]; C=darboux4(mat4(c)); Cinv=invert(C,4)
    Brows=[sum(1<<i for i in range(4) if Cinv[i]>>kk&1) for kk in range(4)]; nf=[]
    for kk in range(4):
        m=0
        for i in range(4):
            if Brows[kk]>>i&1: m^=k[i]
        nf.append(m)
    return (n,[0,1,2,3],conv(nf))
i=start
while i<total and time.time()-t0<budget:
    if i%2==w:
        nn,slots,T=insts[i] if i<n3i else gen4(i-n3i)
        r,c=check(nn,slots,T,'A%d'%w,60); last=i
        key=r if c is None else ('VERIFIED' if c.startswith('VERIFIED') else 'CHECK FAILED'); st[key]+=1
        if key!='VERIFIED': bad.append((i,r,c))
        try:
            sz=os.path.getsize('sat/vA%d.prf'%w)
            if key=='VERIFIED' and sz>2: nontriv+=1; big=max(big,sz)
        except OSError: pass
    i+=1
print('Theorem A re-verification, worker',w,'| killers dim 3:',n3,'reps',len(R3),'; dim 4:',n4,'reps',len(R4),'| instances',total,'(dim-3 family',n3i,') | next index',i,dict(st),'| proofs beyond unit propagation',nontriv,'largest bytes',big,'| problems',bad[:3],'%.0fs'%(time.time()-t0),flush=True)
