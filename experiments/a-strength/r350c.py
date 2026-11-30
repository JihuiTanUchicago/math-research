# r350c.py: family P' = u v (one monomial), P = u*l' + v*l'' (so P P' = 0), l', l'' random linear forms of weight <= wmax in y,z,w.
import sys,random
p=int(sys.argv[1]); seed=int(sys.argv[2]); NN=int(sys.argv[3]); WM=int(sys.argv[4])
sys.argv=[sys.argv[0],str(p),'0',str(seed)]
exec(open('r350.py').read().split("best=0; hist={}")[0])
nm=lambda i:'yzw'[i//p]+str(i%p)
def prod(l1,l2):
    s=set()
    for a in l1:
        for b in l2:
            if a!=b: s^={(min(a,b),max(a,b))}
    return s
best=0; hist={}
for it in range(NN):
    u,v=rnd.sample(range(n),2)
    l1=rnd.sample(range(n),rnd.randint(1,WM)); l2=rnd.sample(range(n),rnd.randint(0,WM))
    P2={(min(u,v),max(u,v))}; P=prod([u],l1)^prod([v],l2)
    if not P: continue
    r=rows_covered(P,P2); hist[len(r)]=hist.get(len(r),0)+1
    if len(r)>best:
        best=len(r); print('rows',r,"P' =",nm(u)+nm(v),'| P =',nm(u),'*',[nm(i) for i in l1],'+',nm(v),'*',[nm(i) for i in l2],flush=True)
print('p',p,"wmax",WM,'histogram:',dict(sorted(hist.items())))
