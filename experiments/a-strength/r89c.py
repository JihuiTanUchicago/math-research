# hyperbolic shape, order zero:  A1^0 B1^0 + A2^0 B2^0 must be a product X*Y of two quadrics in W = V/Lsp (9 variables).
import json, time, sys, itertools, subprocess
exec(open('r89.py').read().split("\nif __name__=='__main__':")[0])
src87=open('r87.py').read().split("\nif __name__=='__main__':")[0]
ns={}; exec(src87,ns); CNF=ns['CNF']
def is_product(G,n,tl,tag):
    quad=[(1<<i)|(1<<j) for i in range(n) for j in range(i+1,n)]; nq=len(quad)
    c=CNF(2*nq); eq={}
    for a,m in enumerate(quad):
        for b,m2 in enumerate(quad):
            if not m&m2: eq.setdefault(m|m2,[]).append(c.AND(a+1,nq+b+1))
    for key in set(eq)|set(G): c.xor(eq.get(key,[]),1 if key in G else 0)
    fn='sat/%s.cnf'%tag
    with open(fn,'w') as f:
        f.write('p cnf %d %d\n'%(c.n,len(c.cl))); f.write(''.join(' '.join(map(str,x))+' 0\n' for x in c.cl))
    out=subprocess.run(['sat/cdcl',fn,str(tl)],capture_output=True,text=True).stdout
    st=out.split('\n')[0]; XY=None
    if st=='s SATISFIABLE':
        mdl=out.split('\nv ')[1].split('\n')[0]
        X={quad[a] for a in range(nq) if mdl[a]=='1'}; Y={quad[a] for a in range(nq) if mdl[nq+a]=='1'}
        assert mul(X,Y)==set(G); XY=(X,Y)
    return st,XY
if __name__=='__main__':
    # control: a random product must be SAT; pqrs + p'q'r's' on 8 disjoint variables must be UNSAT (rank-2 type quartic)
    print('control product:',is_product(mul({3,12},{48,192,5}),9,20,'prod')[0])
    print('control two disjoint quartic monomials (expect UNSAT):',is_product({0b1111,0b11110000},9,60,'prod')[0],flush=True)
    TL=float(sys.argv[1]); t0=time.time(); stats={}; surv=[]
    prs=list(itertools.combinations(range(4),2))
    for ri,K in enumerate(reps):
        B=[K[0],K[1],next(v for v in K if v not in (K[0],K[1],K[0]^K[1]))]
        Tc,L=coordinatise(Torig,B+[1<<10]); Lm=sum(1<<i for i in L); Wv=[i for i in range(NVV) if not (Lm>>i)&1]
        remap=lambda m: sum(1<<Wv.index(i) for i in range(NVV) if (m>>i)&1)
        for c in range(1,64):
            pi=[[0]*4 for _ in range(4)]
            for n,(j,k) in enumerate(prs):
                if (c>>n)&1: pi[j][k]=pi[k][j]=1
            form=lambda x,y: sum(pi[i][j] for i in range(4) for j in range(4) if (x>>i)&1 and (y>>j)&1)&1
            space=[1,2,4,8]; M=[]; ok=True
            while space:
                x=space.pop(0); k=next((i for i,y in enumerate(space) if form(x,y)),None)
                if k is None: ok=False; break
                y=space.pop(k); M+=[x,y]
                space=[v^(x if form(v,y) else 0)^(y if form(v,x) else 0) for v in space]
            if not ok: continue
            Tn=recoordk(Tc,L,M)
            D0=[set() for _ in range(4)]
            for m in Tn:
                if bin(m&Lm).count('1')==1: xor(D0[L.index((m&Lm).bit_length()-1)],m&~Lm)
            G=set()
            for i in range(2):
                for x in mul(D0[2*i],D0[2*i+1]): xor(G,x)
            Gr={remap(m) for m in G}
            st,XY=is_product(Gr,9,TL,'prod')
            key=(ri,st,len(G)==0); stats[key]=stats.get(key,0)+1
            if st!='s UNSATISFIABLE': surv.append((ri,c,M,st,len(G)))
        print('rep',ri,'%.0fs'%(time.time()-t0),flush=True)
    for k in sorted(stats): print(k,stats[k])
    json.dump(surv,open('r89_hyp_surv.json','w')); print('order-zero survivors (hyperbolic):',len(surv))
