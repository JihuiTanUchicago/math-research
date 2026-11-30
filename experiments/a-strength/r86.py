# Round 86: exact SAT formulation of  T = sum f Q[f],  sum_pairs Q[l_i] Q[m_i] = 0.
import subprocess, sys, time, random, itertools, json
exec(open('r84.py').read().split("\nif __name__=='__main__':")[0])
# from r84: NV, names, M, pmul, quad, qidx, T1, T, lhs(Q) uses global F, defect(Q), show
def build(Tt,Fl,extra_units=()):
    # variables 1..468: coefficient n of Q[i] -> 78*i+n+1
    nvar=[6*78]; clauses=[]
    def new():
        nvar[0]+=1; return nvar[0]
    def xor_clauses(lits,par):
        # XOR of variables in lits == par
        lits=list(lits)
        while len(lits)>4:
            t=new(); a,b,c=lits[0],lits[1],lits[2]
            emit([a,b,c,t],0); lits=[t]+lits[3:]
        emit(lits,par)
    def emit(lits,par):
        k=len(lits)
        if k==0:
            if par: clauses.append([])
            return
        for signs in itertools.product([0,1],repeat=k):
            # forbid assignments with wrong parity: assignment a_i = signs_i; parity = sum signs
            if sum(signs)%2!=par:
                clauses.append([(-l if s else l) for l,s in zip(lits,signs)])
    # (L)
    eq={}
    for i in range(6):
        fb=1<<Fl[i]
        for n,m in enumerate(quad):
            if not m&fb: eq.setdefault(m|fb,[]).append(78*i+n+1)
    keys=set(eq)|set(Tt)
    for k in keys: xor_clauses(eq.get(k,[]),1 if k in Tt else 0)
    # (S)
    andv={}
    def AND(a,b):
        if (a,b) not in andv:
            t=new(); andv[(a,b)]=t
            clauses.append([-t,a]); clauses.append([-t,b]); clauses.append([t,-a,-b])
        return andv[(a,b)]
    eqs={}
    for i in range(3):
        for n,m in enumerate(quad):
            for n2,q in enumerate(quad):
                if not m&q:
                    eqs.setdefault(m|q,[]).append(AND(78*(2*i)+n+1,78*(2*i+1)+n2+1))
    for k,l in eqs.items(): xor_clauses(l,0)
    for u in extra_units: clauses.append([u])
    return nvar[0],clauses
def solve(Tt,Fl,tl,tag='x',extra_units=()):
    nv,cl=build(Tt,Fl,extra_units)
    fn='sat/%s.cnf'%tag
    with open(fn,'w') as f:
        f.write('p cnf %d %d\n'%(nv,len(cl)))
        f.write(''.join(' '.join(map(str,c))+' 0\n' for c in cl))
    t0=time.time()
    out=subprocess.run(['sat/cdcl',fn,str(tl)],capture_output=True,text=True).stdout
    st=out.split('\n')[0]
    Q=None
    if st=='s SATISFIABLE':
        m=out.split('\nv ')[1].split('\n')[0]
        Q=[set(quad[n] for n in range(78) if m[78*i+n]=='1') for i in range(6)]
    return st,Q,nv,len(cl),time.time()-t0,out.strip().split('\n')[-1]
def check(Q,Tt,Fl):
    out=set()
    for i in range(6): out^=pmul({1<<Fl[i]},Q[i])
    return out==Tt and not defect(Q)
if __name__=='__main__':
    tl=float(sys.argv[1])
    rng=random.Random(5)
    def rl(): return {1<<k for k in range(NV) if rng.random()<0.3} or {1}
    # control (a): planted satisfiable
    Qp=[]
    for i in range(3):
        lam=rl(); Qp+=[pmul(lam,rl()),pmul(lam,rl())]
    Tp=set()
    for i in range(6): Tp^=pmul({1<<F[i]},Qp[i])
    r=solve(Tp,F,60,'ctlA'); print('control A (planted):',r[0],'vars',r[2],'clauses',r[3],'%.1fs'%r[4],r[5],'verified' if r[1] and check(r[1],Tp,F) else '',flush=True)
    # control (b): K*+u2 family: variables 10=p,11=q,12=r ; T = T1 + (p+u2)(q+u3)(r+x23); pairs (u1,q),(u4,r),(p,u2)
    Tb=set(T1)
    for m in pmul(pmul({1<<10,1<<2},{1<<11,1<<3}),{1<<12,1<<7}): Tb^={m}
    Fb=[1,11,4,12,10,2]
    r=solve(Tb,Fb,tl,'ctlB'); print('control B (K*+u2, expected UNSAT):',r[0],'vars',r[2],'clauses',r[3],'%.1fs'%r[4],r[5],flush=True)
    # target
    r=solve(T,F,tl,'target'); print('TARGET pairing (u0,u3),(u1,u),(u2,x\'):',r[0],'vars',r[2],'clauses',r[3],'%.1fs'%r[4],r[5],flush=True)
    if r[1]:
        print('verified:',check(r[1],T,F))
        for i in range(6): print(names[F[i]],':',show(r[1][i]))
        json.dump([sorted(q) for q in r[1]],open('r86_solution.json','w'))
