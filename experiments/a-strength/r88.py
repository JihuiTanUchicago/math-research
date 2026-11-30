# Round 88: case (c): degenerate pairings, dim Lsp = 5, WLOG m3 = 0.
import json, time, sys, os, itertools, subprocess, random
exec(open('r80.py').read().split("\nif __name__=='__main__':")[0])   # brings r79b (coordinatise, Torig, mul, xor, lin, modK, echelon), dihedral G, reps, red
NVV=13
quadm=[(1<<i)|(1<<j) for i in range(NVV) for j in range(i+1,NVV)]
def sat_degenerate(Tt,Fl,tl,tag):
    # Fl: 5 variable indices (l1,m1,l2,m2,l3).  Q[0..4] multiply them, Q[5] = A3 has no form. pairs (0,1),(2,3),(4,5)
    nvar=[6*78]; clauses=[]
    def new():
        nvar[0]+=1; return nvar[0]
    def emit(lits,par):
        k=len(lits)
        if k==0:
            if par: clauses.append([])
            return
        for signs in itertools.product([0,1],repeat=k):
            if sum(signs)%2!=par: clauses.append([(-l if s else l) for l,s in zip(lits,signs)])
    def xorc(lits,par):
        lits=list(lits)
        while len(lits)>4:
            t=new(); emit([lits[0],lits[1],lits[2],t],0); lits=[t]+lits[3:]
        emit(lits,par)
    eq={}
    for i in range(5):
        fb=1<<Fl[i]
        for n,m in enumerate(quadm):
            if not m&fb: eq.setdefault(m|fb,[]).append(78*i+n+1)
    for k in set(eq)|set(Tt): xorc(eq.get(k,[]),1 if k in Tt else 0)
    andv={}
    def AND(a,b):
        if (a,b) not in andv:
            t=new(); andv[(a,b)]=t; clauses.extend([[-t,a],[-t,b],[t,-a,-b]])
        return andv[(a,b)]
    eqs={}
    for i in range(3):
        for n,m in enumerate(quadm):
            for n2,q in enumerate(quadm):
                if not m&q: eqs.setdefault(m|q,[]).append(AND(78*(2*i)+n+1,78*(2*i+1)+n2+1))
    for k,l in eqs.items(): xorc(l,0)
    fn='sat/%s.cnf'%tag
    with open(fn,'w') as f:
        f.write('p cnf %d %d\n'%(nvar[0],len(clauses))); f.write(''.join(' '.join(map(str,c))+' 0\n' for c in clauses))
    out=subprocess.run(['sat/cdcl',fn,str(tl)],capture_output=True,text=True).stdout
    st=out.split('\n')[0]; Q=None
    if st=='s SATISFIABLE':
        mdl=out.split('\nv ')[1].split('\n')[0]
        Q=[set(quadm[n] for n in range(78) if mdl[78*i+n]=='1') for i in range(6)]
    return st,Q
def verify_deg(Q,Tt,Fl):
    a=1<<NVV
    P1=mul({a|(1<<Fl[0])},{0}) if False else None
    tot=set()
    pairs_=[(Fl[0],Fl[1],Q[1],Q[0]),(Fl[2],Fl[3],Q[3],Q[2])]
    for l,m,A,B in pairs_:
        P={a|(1<<l)}^set(A); Qq={a|(1<<m)}^set(B)
        for x in mul(P,Qq): xor(tot,x)
    P={a|(1<<Fl[4])}^set(Q[5])
    for x in mul(P,set(Q[4])): xor(tot,x)
    return tot=={a|m for m in Tt}
def rank5(pi):
    rows=[sum(pi[i][j]<<j for j in range(5)) for i in range(5)]
    piv={}; r=0
    for v in rows:
        while v:
            h=v.bit_length()-1
            if h in piv: v^=piv[h]
            else: piv[h]=v; r+=1; break
    return r
pairs5=list(itertools.combinations(range(5),2))
def order_zero(Tc,L):
    Lm=sum(1<<i for i in L); Wv=[i for i in range(NVV) if not (Lm>>i)&1]
    C=[set() for _ in L]
    for m in Tc:
        assert m&Lm
        if bin(m&Lm).count('1')==1: xor(C[L.index((m&Lm).bit_length()-1)],m&~Lm)
    prods=[mul(C[j],C[k]) for j,k in pairs5]
    wq=[(1<<a)|(1<<b) for a,b in itertools.combinations(Wv,2)]
    out=[]
    for nu in range(1,32):
        Cn=set()
        for j in range(5):
            if (nu>>j)&1: Cn^=C[j]
        cols=[P for P in prods]+[mul({q},Cn) for q in wq]
        monos=sorted(set().union(*cols)) if any(cols) else []
        idx={m:i for i,m in enumerate(monos)}
        vecs=[sum(1<<idx[m] for m in P) for P in cols]
        basis=[]; ker=[]
        for n,v in enumerate(vecs):
            comb=1<<n
            for bv,bc in basis:
                if v&(bv&-bv): v^=bv; comb^=bc
            if v: basis.append((v,comb))
            else: ker.append(comb)
        pis=set()
        # projection of kernel to the first 10 coordinates
        proj=[]; pv={}
        for kv in ker:
            v=kv&1023
            while v:
                h=v.bit_length()-1
                if h in pv: v^=pv[h]
                else: pv[h]=v; break
        pb=list(pv.values())
        for s in range(1,1<<len(pb)):
            comb=0
            for i in range(len(pb)):
                if (s>>i)&1: comb^=pb[i]
            pi=[[0]*5 for _ in range(5)]
            for n,(j,k) in enumerate(pairs5):
                if (comb>>n)&1: pi[j][k]=pi[k][j]=1
            if rank5(pi)!=4: continue
            # radical
            rho=next(v for v in range(1,32) if all(sum(pi[i][j] for j in range(5) if (v>>j)&1)%2==0 for i in range(5)))
            if rho==(nu&-nu): out.append((nu,comb,rho,pi))   # WLOG radical = canonical vector outside ker nu (gauge l3 -> l3 + h, h in H)
    return out,C
def basis_for(nu,pi,rho):
    form=lambda a,b: sum(pi[i][j] for i in range(5) for j in range(5) if (a>>i)&1 and (b>>j)&1)&1
    H=[v for v in range(1,32) if bin(v&nu).count('1')%2==0]
    # basis of H
    hb=[]; span={0}
    for v in H:
        if v not in span:
            hb.append(v); span|={s^v for s in span}
    space=hb[:]; outb=[]
    while space:
        a=space.pop(0); k=next(i for i,b in enumerate(space) if form(a,b)); b=space.pop(k)
        outb+=[a,b]
        space=[v^(a if form(v,b) else 0)^(b if form(v,a) else 0) for v in space]
    return outb+[rho]        # rows of M in e-coordinates
def inv5(rows):
    aug=[(rows[i],1<<i) for i in range(5)]
    for c in range(5):
        p=next(i for i in range(c,5) if (aug[i][0]>>c)&1)
        aug[c],aug[p]=aug[p],aug[c]
        for i in range(5):
            if i!=c and (aug[i][0]>>c)&1: aug[i]=(aug[i][0]^aug[c][0],aug[i][1]^aug[c][1])
    return [a[1] for a in aug]
def recoord(Tc,L,Mrows):
    Mi=inv5(Mrows)       # rows of M^{-1}: e_j = sum_a Mi[j]_a form_a   (since forms = M e)
    Lm=sum(1<<i for i in L); out=set()
    img=[sum(1<<L[a] for a in range(5) if (Mi[j]>>a)&1) for j in range(5)]
    for m in Tc:
        P={m&~Lm}
        for j in range(5):
            if (m>>L[j])&1: P=mul(P,lin(img[j]))
        for x in P: xor(out,x)
    return out
def process(forms,tl=10,tag='deg'):
    Tc,L=coordinatise(Torig,forms)
    Lm=sum(1<<i for i in L)
    if any(not m&Lm for m in Tc): return None
    cands,C=order_zero(Tc,L)
    res={'cands':len(cands),'UNSAT':0,'SAT':0,'UNK':0,'hit':None}
    for nu,comb,rho,pi in cands:
        Mrows=basis_for(nu,pi,rho)
        Tn=recoord(Tc,L,Mrows)
        st,Q=sat_degenerate(Tn,L,tl,tag)
        if st=='s UNSATISFIABLE': res['UNSAT']+=1
        elif st=='s SATISFIABLE':
            res['SAT']+=1; ok=verify_deg(Q,Tn,L); res['hit']=dict(forms=forms,nu=nu,comb=comb,Mrows=Mrows,L=L,Q=[sorted(q) for q in Q],Tn=sorted(Tn),verified=ok)
            return res
        else: res['UNK']+=1
    return res
if __name__=='__main__':
    rng=random.Random(3)
    # control: planted degenerate decomposition on coordinate forms 0..4
    def rl(): return {1<<k for k in range(NVV) if rng.random()<0.3} or {1}
    Fl=[0,1,2,3,4]; Qp=[]
    for i in range(3):
        lam=rl(); Qp+=[mul(lam,rl()),mul(lam,rl())]
    Tp=set()
    for i in range(5):
        for x in mul({1<<Fl[i]},Qp[i]): xor(Tp,x)
    st,Q=sat_degenerate(Tp,Fl,30,'degctl'); print('control planted degenerate:',st,'verified' if Q and verify_deg(Q,Tp,Fl) else '',flush=True)
    # control 2: perturb T by a monomial outside the ideal of forms -> must be UNSAT
    st,Q=sat_degenerate(Tp^{(1<<10)|(1<<11)|(1<<12)},Fl,30,'degctl'); print('control off-ideal (expect UNSAT):',st,flush=True)
    t0=time.time()
    Kstar=[1<<1,1<<4,(1<<10)|(1<<2),(1<<11)|(1<<3),(1<<12)|(1<<7)]
    r=process(Kstar); print('K*:',{k:v for k,v in r.items() if k!='hit'},'%.0fs'%(time.time()-t0),flush=True)
    if r['hit']: json.dump(r['hit'],open('r88_hit.json','w')); print('HIT verified:',r['hit']['verified'])
