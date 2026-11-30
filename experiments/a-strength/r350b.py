# r350b.py: structured families for r350:  P' = u*l,  P = u*l' + l*l''  (then P P' = 0 identically); u a variable, l,l',l'' sparse linear forms.
import sys,random
sys.argv=[sys.argv[0],sys.argv[1],'0',sys.argv[3]]+sys.argv[4:]
N=int(sys.argv[4]) if len(sys.argv)>4 else 20000; wmax=int(sys.argv[5]) if len(sys.argv)>5 else 3
exec(open('r350.py').read().split("best=0; hist={}")[0])
N=int(sys.argv[4]); wmax=int(sys.argv[5])
def lf(k): return rnd.sample(range(n),k)
def prod(l1,l2):
    s=set()
    for a in l1:
        for b in l2:
            if a!=b: s^={(min(a,b),max(a,b))}
    return s
best=0; hist={}; nm=lambda i:'yzw'[i//p]+str(i%p)
for it in range(N):
    u=[rnd.randrange(n)]; l=lf(rnd.randint(1,wmax)); l1=lf(rnd.randint(1,wmax)); l2=lf(rnd.randint(0,wmax))
    P2=prod(u,l); P=prod(u,l1)^prod(l,l2)
    if not P or not P2: continue
    assert Tr_quad_quad_zero(P,P2)
    r=rows_covered(P,P2); hist[len(r)]=hist.get(len(r),0)+1
    if len(r)>best:
        best=len(r)
        print('rows',r,'u =',nm(u[0]),'l =',[nm(i) for i in l],"l' =",[nm(i) for i in l1],"l'' =",[nm(i) for i in l2],flush=True)
print('p',p,'histogram:',dict(sorted(hist.items())))
