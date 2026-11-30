import sys,itertools,collections,subprocess,os,time
exec(open('r247.py').read().split("\nif __name__=='__main__'")[0])
n=10; C5=[(i,(i+1)%5) for i in range(5)]
T0={(1<<e)|(1<<(5+v_))|(1<<(5+w)) for e,(v_,w) in enumerate(C5)}
v=lambda *a: sum(1<<i for i in a)
reps=[[v(0),v(7),v(9)],[v(0,5),v(7),v(9)],[v(0,5,6),v(7),v(9)],[v(5),v(6),v(8)],[v(5),v(6,7),v(8)]]
CR=[[{t>>3 for t in c} for c in forced(T0,n,K)] for K in reps]   # 7 vars: bits 0..6
qm=[a|b for a,b in itertools.combinations([1<<i for i in range(14)],2)]; qi={m:i for i,m in enumerate(qm)}
idx=[(j,k) for j in range(6) for k in range(j+1,6)]
def matchings(S):
    if not S: yield []; return
    a=S[0]
    for b in S[1:]:
        rest=[x for x in S if x not in (a,b)]
        for m in matchings(rest): yield [(a,b)]+m
def encode(i,j,fn,mode='pf',fixpi=None):
    C=CR[i]+[{q<<7 for q in c} for c in CR[j]]
    nv=[0]; cl=[]
    def new(): nv[0]+=1; return nv[0]
    PI={jk:new() for jk in idx}; R1=[new() for _ in qm]; R2=[new() for _ in qm]
    def AND(lits):
        g=new()
        for l in lits: cl.append([-g,l])
        cl.append([g]+[-l for l in lits]); return g
    def XOR(lits,rhs):
        lits=list(lits)
        while len(lits)>4:
            a,b,c=lits[:3]; t=new(); XOR4([a,b,c,t],0); lits=[t]+lits[3:]
        XOR4(lits,rhs)
    def XOR4(lits,rhs):
        k=len(lits)
        if k==0:
            if rhs: cl.append([])
            return
        for bits in range(1<<k):
            if bin(bits).count('1')%2!=rhs:   # forbid assignments with wrong parity: assignment bits -> clause negating it
                cl.append([(-lits[t] if bits>>t&1 else lits[t]) for t in range(k)])
    terms=collections.defaultdict(list)
    for (a,b) in idx:
        for q in pm(C[a],C[b]): terms[q].append(PI[(a,b)])
    for m in qm:
        for m2 in qm:
            if not m&m2: terms[m|m2].append((m,m2))
    gate={}
    for q,ts in terms.items():
        lits=[]
        for t in ts:
            if isinstance(t,tuple):
                if t not in gate: gate[t]=AND([R1[qi[t[0]]],R2[qi[t[1]]]])
                lits.append(gate[t])
            else: lits.append(t)
        XOR(lits,0)
    if mode=='pf':
        XOR([AND([PI[p] for p in m]) for m in matchings(list(range(6)))],1)
    if fixpi is not None:
        for jk in idx: cl.append([PI[jk] if jk in fixpi else -PI[jk]])
    with open(fn,'w') as f:
        f.write('p cnf %d %d\n'%(nv[0],len(cl)))
        for c in cl: f.write(' '.join(map(str,c))+' 0\n')
    return C,PI,R1,R2,nv[0],len(cl)
def run(fn,tl=60):
    prf=fn+'.prf'; env=dict(os.environ,PROOF=prf)
    o=subprocess.run(['sat/cdclp',fn,str(tl)],capture_output=True,text=True,env=env).stdout.split('\n')
    res=([l for l in o if l.startswith('s ')] or ['none'])[0]; model=([l[2:] for l in o if l.startswith('v ')] or [None])[0]
    conf=([l for l in o if 'conflicts' in l] or [''])[0]
    return res,model,conf,prf
def verify(C,PI,R1,R2,model):
    P=set()
    for (a,b) in idx:
        if model[PI[(a,b)]-1]=='1': P^=pm(C[a],C[b])
    r1={qm[k] for k in range(91) if model[R1[k]-1]=='1'}; r2={qm[k] for k in range(91) if model[R2[k]-1]=='1'}
    M=[0]*6
    for (a,b) in idx:
        if model[PI[(a,b)]-1]=='1': M[a]|=1<<b; M[b]|=1<<a
    return not (P^pm(r1,r2)), rank(M), r1, r2
if __name__=='__main__':
    C,PI,R1,R2,nv,nc=encode(3,3,'sat/r257c.cnf',mode='none',fixpi={(0,3)})
    res,model,conf,_=run('sat/r257c.cnf'); print('control c1 (pi = C_1 wedge C_4 forced):',res,conf,'| vars',nv,'clauses',nc)
    if model: print('   exact verification of the model, rank:',verify(C,PI,R1,R2,model)[:2])
    C,PI,R1,R2,nv,nc=encode(3,3,'sat/r257c.cnf',mode='none',fixpi={(0,1),(2,3),(4,5)})
    res,model,conf,_=run('sat/r257c.cnf'); print('control c1b (a fixed rank-6 pi, no Pfaffian clause):',res,conf)
    t0=time.time()
    for i in range(5):
        for j in range(i,5):
            fn='sat/r257_%d%d.cnf'%(i,j); C,PI,R1,R2,nv,nc=encode(i,j,fn)
            res,model,conf,prf=run(fn,60); extra=''
            if res=='s UNSATISFIABLE':
                extra=subprocess.run(['sat/rup',fn,prf],capture_output=True,text=True).stdout.strip()+' | proof lines %d'%sum(1 for _ in open(prf))
            elif model:
                ok,rk_,r1,r2=verify(C,PI,R1,R2,model); extra='model verifies: %s, rank(pi) = %d'%(ok,rk_)
            print('pair',i,j,res,conf,extra,'| t=%.0f'%(time.time()-t0),flush=True)
            if time.time()-t0>460: sys.exit()
