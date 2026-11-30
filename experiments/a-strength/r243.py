import sys,os,time,collections,itertools
w=int(sys.argv[1]); budget=float(sys.argv[2]); sys.argv=['x']
src=open('r232.py').read().split("n=12; T0=")[0]; exec(src)
exec(open('r240.py').read().split("\nif __name__=='__main__'")[0])
n=13; C5=[(i,(i+1)%5) for i in range(5)]
T0={(1<<e)|(1<<(5+v))|(1<<(5+w)) for e,(v,w) in enumerate(C5)}|{(1<<10)|(1<<11)|(1<<12)}
def conv(newforms):
    NB=complete(newforms,n); inv=invert(NB,n); img=[{1<<j for j in range(n) if inv[v]>>j&1} for v in range(n)]; Tn=set()
    for mono in T0:
        P={0}
        for v in range(n):
            if mono>>v&1: P=pm(P,img[v])
        Tn^=P
    return sorted(Tn)
# killers of dim 4 of T: verify the claim 'K1(3) + f' by direct enumeration is too big for kind3 at n = 13? [13,4]_2 is 3.3e9: skip; use Lemma SPLIT.
K3=[tuple(map(int,l.split())) for l in open('r242_C5_k3.txt').read().strip().split('\n')]
forms4=[c for c in range(64) if rank(mat4(c))==4]
insts=[]
for k in K3:                      # all 30 (no symmetry reduction: cheap enough), f = x only (GL3 on <x,u,v> fixes xuv and is transitive on nonzero forms)
    F=list(k)+[1<<10]
    for c in forms4:              # two two-form pairs + formless pair
        C=darboux4(mat4(c)); Cinv=invert(C,4); Brows=[sum(1<<i for i in range(4) if Cinv[i]>>kk&1) for kk in range(4)]; nf=[]
        for kk in range(4):
            m=0
            for i in range(4):
                if Brows[kk]>>i&1: m^=F[i]
            nf.append(m)
        insts.append((n,[0,1,2,3,-1,-1],conv(nf)))
    S=sorted(span(F))[1:]; seen=set()   # one two-form pair + two single-form pairs with free quadrics
    for p in S:
        for q in S:
            if q<=p: continue
            pl=frozenset(span([p,q]))
            for r in S:
                if r in pl: continue
                for s2 in S:
                    if s2<=r or len(span([p,q,r,s2]))!=16: continue
                    key=(pl,r,s2)
                    if key in seen: continue
                    seen.add(key); insts.append((n,[0,1,2,-1,3,-1],conv([p,q,r,s2])))
t0=time.time(); st=collections.Counter(); bad=[]; nontriv=0; i=0
for i,(nn,slots,T) in enumerate(insts):
    if i%2!=w: continue
    if time.time()-t0>budget: st['not run']+=1; continue
    r,c=check(nn,slots,T,'B%d'%w,60)
    key=r if c is None else ('VERIFIED' if c.startswith('VERIFIED') else 'CHECK FAILED'); st[key]+=1
    if key!='VERIFIED': bad.append((i,r,c))
    elif os.path.getsize('sat/vB%d.prf'%w)>2: nontriv+=1
print('Theorem B, forms spanning a 4-dim killer K1(3) + x: worker',w,'instances',len(insts),dict(st),'| beyond unit propagation',nontriv,'| problems',bad[:3],'%.0fs'%(time.time()-t0),flush=True)
