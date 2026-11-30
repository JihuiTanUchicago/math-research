import sys,itertools,collections,time,os
exec(open('r219.py').read().split("if __name__")[0])
exec(open('r217.py').read().split("C5=[(i")[0].split("def batchN")[0]); 
def matchings(items):
    if not items: yield []; return
    a=items[0]; rest=items[1:]
    for m in matchings(rest): yield [(a,-1)]+m
    for i,b in enumerate(rest):
        for m in matchings(rest[:i]+rest[i+1:]): yield [(a,b)]+m
tag=os.getpid(); C5=[(i,(i+1)%5) for i in range(5)]; ed=C5+[(5+i,5+(i+1)%5) for i in range(5)]
n=20; T=[(1<<e)|(1<<(10+v))|(1<<(10+w)) for e,(v,w) in enumerate(ed)]; label=['X1']*5+['X2']*5+['U1']*5+['U2']*5
types=[(F(('X1','U1')),F(('X2','U2'))),(F(('X1','U2')),F(('U1','X2'))),(F(('X1','X2')),F(('U1','U2'))),
       (F(('X1','U1')),F(('X1','U1'))),(F(('X1',)),F(('U1',))),(F(('X2','U2')),F(('X2','U2'))),(F(('X2',)),F(('U2',)))]
def XU(f):
    c=comp(f); return F(('U%d'%c,)) if f<10 else F(('X%d'%c,'U%d'%c))
def comp(f): return (1 if f<5 else 2) if f<10 else (1 if f<15 else 2)
def XUc(f): c=comp(f); return F(('X%d'%c,'U%d'%c))
def UUc(f): c=comp(f); return F(('U%d'%c,))
def run(cov,npairs):
    res=collections.Counter(); bad=[]
    for m in matchings(cov):
        if len(m)>npairs: continue
        nfree=npairs-len(m)
        for tc in itertools.combinations_with_replacement(range(7),nfree):
            slots=[];cls=[]
            for a,b in m:
                slots+=[a,b]
                # quadric at slot of a multiplies a: class XU of a's component; partner slot: if b is a form: XU of b; if b = -1: free quadric
                # single-form pair (a, -1): Quad at the -1 slot is A (partner of a's own quadric): allow class U U of a's component (UX-degenerate) : try both options below
                cls+=[XU(a), XU(b) if b>=0 else 'opt']
            for t in tc: slots+=[-1,-1]; cls+=list(types[t])
            opts=[i for i,c in enumerate(cls) if c=='opt']
            for choice in itertools.product((0,1,2),repeat=len(opts)):
                c2=list(cls)
                for i,ch in zip(opts,choice):
                    f=slots[i-1]; c2[i]=[None,UUc(f),XUc(f)][ch]
                encode(n,label,slots,c2,T,'sat/u%d.cnf'%tag); r,_=solve('sat/u%d.cnf'%tag,30); res[r]+=1
                if r!='s UNSATISFIABLE': bad.append((slots,[tuple(sorted(c)) if c else None for c in c2])); 
    return res,bad
t0=time.time(); which=sys.argv[1]
cov1=[10,12,13]; mix1=[10,12,3]; cov2=[15,17,18]; mix2=[15,17,8]
forms={'cm':cov1+mix2,'mm':mix1+mix2,'c4u':cov1+[11]+cov2,'c4x':cov1+[0]+cov2,'m4u':mix1+[11]+cov2,'c4c4':cov1+[11]+cov2+[16]}[which]
m6=[(f,-1) for f in forms]
slots=[x for p in m6 for x in p]; cls=[]
for f in forms: cls+=[XU(f),None]
encode(n,label,slots,cls,T,'sat/u%d.cnf'%tag); print(which,'sanity: 6 slices by the forms:',solve('sat/u%d.cnf'%tag,30)[0],flush=True)
r,b=run(forms,5); print(which,'2 C5, 5 pairs, graded:',dict(r),'non-UNSAT',b[:3],'%.0fs'%(time.time()-t0),flush=True)
