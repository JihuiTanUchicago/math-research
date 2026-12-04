import sys,itertools,random
sys.argv=['x','1','0','0']
exec(open('/tmp/rev218/check.py').read().split('stats=defaultdict(int)')[0])
rng=random.Random(5)
def rand_colouring(oc,need1):
    # random valid colouring by rejection on random greedy
    k=len(oc); n=4*k; att={}
    for j,(ci,li,pos) in enumerate(oc): att[4*j+1 if pos else 4*j]=li
    ps=sorted(att)
    while True:
        col=[None]*n
        for p in ps:
            o=[c for c in (1,2,3) if c!=att[p]]; rng.shuffle(o); col[(p-1)%n],col[p]=o
        ok=True
        for i in range(n):
            if col[i] is None:
                opts=[c for c in (1,2,3) if c!=col[(i-1)%n] and c!=col[(i+1)%n]]
                if not opts: ok=False;break
                col[i]=rng.choice(opts)
        if not ok or any(col[i]==col[(i+1)%n] for i in range(n)): continue
        if need1:
            good=all(1 in [col[(p+t)%n] for t in range(((ps[(i+1)%len(ps)]-p)%n) or n)] for i,p in enumerate(ps))
            if not good: continue
        return att,col
forms=[[[(0,a),(1,b),(2,c)] for a,b,c in itertools.product((0,1),repeat=3)]]
for _ in range(4):
    f=[[(v,rng.random()<0.5) for v in rng.sample(range(4),3)] for _ in range(rng.randint(8,12))]
    forms.append(f)
for cl in forms:
    nv=max(v for c in cl for v,_ in c)+1; occ=cycles(cl); t=sum(2*len(o) for o in occ.values())
    res=[]
    for need1 in (True,False,False):
        ch={v:rand_colouring(oc,need1) for v,oc in occ.items()}; cells=build(cl,occ,ch)
        res.append((need1,acyc(cells),tight(cells),nuind(cells)))
    print('sat',sat(cl,nv),'t',t,'cells',len(cells),res)
