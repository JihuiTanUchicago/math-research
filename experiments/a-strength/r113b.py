# two-stage decision of "a C has a 2-term decomposition" for a cubic C on 8 variables: killers of dim <= 4 + fixed-pairing SAT.
import subprocess, itertools, json, time, random, sys, collections
exec(open('r97.py').read().split("\nif __name__=='__main__':")[0])   # coordinatise, recoordk, mul, xor, verify-ish
NVc=8
def killers(C,k):
    o=subprocess.run(['sat/kgen',str(NVc),str(k),'0','x']+[str(m) for m in C],capture_output=True,text=True)
    return [[int(x) for x in ln.split()] for ln in o.stdout.strip().split('\n') if ln.strip()]
prs=list(itertools.combinations(range(4),2)); F28=[]
for c in range(1,64):
    pi=[[0]*4 for _ in range(4)]
    for n_,(j,k) in enumerate(prs):
        if (c>>n_)&1: pi[j][k]=pi[k][j]=1
    form=lambda x,y: sum(pi[i][j] for i in range(4) for j in range(4) if (x>>i)&1 and (y>>j)&1)&1
    space=[1,2,4,8]; M=[]; ok=True
    while space:
        x=space.pop(0); k=next((i for i,y in enumerate(space) if form(x,y)),None)
        if k is None: ok=False; break
        y=space.pop(k); M+=[x,y]
        space=[v^(x if form(v,y) else 0)^(y if form(v,x) else 0) for v in space]
    if ok: F28.append(M)
def bsat(insts,tag,tl=20):
    fn='sat/c8_%s.q'%tag
    with open(fn,'w') as f:
        f.write('%d\n'%len(insts))
        for slots,Tn in insts: f.write('8 '+' '.join(map(str,slots))+' %d '%len(Tn)+' '.join(map(str,sorted(Tn)))+'\n')
    o=subprocess.run(['sat/cdcl4','-b',fn,str(tl)],capture_output=True,text=True).stdout
    return [ln for ln in o.split('\n') if ln.startswith('s ')]
def decide(C,tag='x',maxk4=400):
    C=set(C); ks={k:killers(C,k) for k in (1,2,3,4)}
    lam=next((k for k in (1,2,3,4) if ks[k]),5)
    if lam<=2: return lam,'s<=2 (slices)',ks
    if lam==5: return lam,'s>=3 (no killer of dim <= 4)',ks
    stats=collections.Counter()
    for B in ks[3]:
        Tc,L=coordinatise(C,B); insts=[]
        for rows in itertools.permutations(range(1,8),3):
            if rows[0]^rows[1]==rows[2]: continue
            insts.append(([L[0],L[1],L[2],-1,-2,-2],recoordk(Tc,L,list(rows))))
        sts=bsat(insts,tag); stats.update(sts)
        if 's SATISFIABLE' in sts: return lam,'s<=2 (SAT, rank 3)',ks
    for B in ks[4][:maxk4]:
        Tc,L=coordinatise(C,B); insts=[([L[0],L[1],L[2],L[3],-2,-2],recoordk(Tc,L,M)) for M in F28]
        sts=bsat(insts,tag); stats.update(sts)
        if 's SATISFIABLE' in sts: return lam,'s<=2 (SAT, rank 4)',ks
    if len(ks[4])>maxk4: return lam,'undecided (only %d of %d killers tried) %s'%(maxk4,len(ks[4]),dict(stats)),ks
    if stats.get('s UNKNOWN'): return lam,'undecided (timeouts) %s'%dict(stats),ks
    return lam,'s>=3 CERTIFIED (all %d + %d killers, all structures UNSAT)'%(len(ks[3]),len(ks[4])),ks
if __name__=='__main__':
    def T(*ts): return {sum(1<<(int(ch)-1) for ch in t) for t in ts}
    t0=time.time()
    for name,C in (('123+456+178',T('123','456','178')),('123+456+147+258',T('123','456','147','258')),('123+456+147+258+368',T('123','456','147','258','368'))):
        lam,r,ks=decide(C); print('%-28s lambda %d killers(3,4)=(%d,%d) -> %s  %.0fs'%(name,lam,len(ks[3]),len(ks[4]),r,time.time()-t0),flush=True)
    rng=random.Random(8); tri=[sum(1<<i for i in c) for c in itertools.combinations(range(8),3)]; res=collections.Counter(); found=[]
    while time.time()-t0<float(sys.argv[1]):
        C={m for m in tri if rng.random()<rng.choice([0.2,0.35,0.5])}
        if not C: continue
        lam,r,ks=decide(C); res[(lam,r.split(' (')[0])]+=1
        if r.startswith('s>=3'): found.append(sorted(C)); print('  s >= 3:',lam,r,sorted(C),flush=True)
    print(dict(res)); json.dump(found,open('r113_s3.json','w'))
