# JOB 2: the 4 hyperbolic survivors: fix A3^0 = X for every X with X*Y = G solvable, then SAT.
import json, time, sys, itertools, subprocess
exec(open('r89d.py').read().split("\nif __name__=='__main__':")[0])
ns={}; exec(open('r87.py').read().split("\nif __name__=='__main__':")[0],ns); CNF=ns['CNF']
quad13=[(1<<i)|(1<<j) for i in range(13) for j in range(i+1,13)]; q13={m:k for k,m in enumerate(quad13)}
def sat_slots(Tt,slots,units,tl,tag):
    c=CNF(6*78); eq={}
    for i in range(6):
        if slots[i]<0: continue
        fb=1<<slots[i]
        for n,m in enumerate(quad13):
            if not m&fb: eq.setdefault(m|fb,[]).append(78*i+n+1)
    for k in set(eq)|set(Tt): c.xor(eq.get(k,[]),1 if k in Tt else 0)
    eqs={}
    for i in range(3):
        for n,m in enumerate(quad13):
            for n2,q in enumerate(quad13):
                if not m&q: eqs.setdefault(m|q,[]).append(c.AND(78*(2*i)+n+1,78*(2*i+1)+n2+1))
    for k,l in eqs.items(): c.xor(l,0)
    for u in units: c.cl.append([u])
    fn='sat/%s.cnf'%tag
    with open(fn,'w') as f:
        f.write('p cnf %d %d\n'%(c.n,len(c.cl))); f.write(''.join(' '.join(map(str,x))+' 0\n' for x in c.cl))
    out=subprocess.run(['sat/cdcl',fn,str(tl)],capture_output=True,text=True).stdout
    st=out.split('\n')[0]; Q=None
    if st=='s SATISFIABLE':
        mdl=out.split('\nv ')[1].split('\n')[0]; Q=[set(quad13[n] for n in range(78) if mdl[78*i+n]=='1') for i in range(6)]
    return st,Q
if __name__=='__main__':
    TL=float(sys.argv[1]); surv=json.load(open('r89_hyp_surv.json')); t0=time.time(); res=[]
    for ri,c,M,_,d,gl in surv:
        K=reps[ri]; B=[K[0],K[1],next(v for v in K if v not in (K[0],K[1],K[0]^K[1]))]
        Tc,L=coordinatise(Torig,B+[1<<10]); Lm=sum(1<<i for i in L); Wv=[i for i in range(NVV) if not (Lm>>i)&1]
        Tn=recoordk(Tc,L,M)
        D0=[set() for _ in range(4)]
        for m in Tn:
            if bin(m&Lm).count('1')==1: xor(D0[L.index((m&Lm).bit_length()-1)],m&~Lm)
        G=set()
        for i in range(2):
            for x in mul(D0[2*i],D0[2*i+1]): xor(G,x)
        remap=lambda m: sum(1<<Wv.index(i) for i in range(NVV) if (m>>i)&1)
        back=lambda m: sum(1<<Wv[i] for i in range(9) if (m>>i)&1)
        Gr={remap(m) for m in G}
        ker=ann2(Gr); Xs=[]
        for s in range(1,1<<len(ker)):
            comb=0
            for i in range(len(ker)):
                if (s>>i)&1: comb^=ker[i]
            X={quad9[n] for n in range(36) if (comb>>n)&1}
            if solveY(X,Gr): Xs.append(X)
        print('survivor',ri,c,'forms rows',M,'|G|',len(G),'valid X count',len(Xs),flush=True)
        slots=[L[0],L[1],L[2],L[3],-1,-1]
        wq=[(1<<a)|(1<<b) for a,b in itertools.combinations(Wv,2)]
        stats={}
        for X in Xs:
            Xb={back(m) for m in X}
            units=[(78*5+q13[m]+1) if m in Xb else -(78*5+q13[m]+1) for m in wq]     # slot 5 = A3 (pairs with slot 4 = B3)
            st,Q=sat_slots(Tn,slots,units,TL,'hyp')
            stats[st]=stats.get(st,0)+1
            if Q: res.append(dict(ri=ri,c=c,M=M,L=L,slots=slots,Tn=sorted(Tn),Q=[sorted(q) for q in Q],ver=verify_slots(Q,Tn,slots))); print('  SAT, verified',res[-1]['ver'],flush=True); break
            if time.time()-t0>float(sys.argv[2]): break
        print('  ',stats,'%.0fs'%(time.time()-t0),flush=True)
        if time.time()-t0>float(sys.argv[2]): break
    json.dump(res,open('r91_hits.json','w'))
