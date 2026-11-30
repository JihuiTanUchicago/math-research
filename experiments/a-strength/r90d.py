# case (b), normal form: pairs = symplectic basis of K1' (4-dim killer), third pair (x, z), z in V1 \ K1'.
import json, time, sys, os, itertools
exec(open('r90c.py').read().split("\nif __name__=='__main__':")[0])
exec(open('r89.py').read().split("def complete")[0].split("def invk")[1].join(["def invk",""]) if False else "")
def invk(rows,k):
    aug=[(rows[i],1<<i) for i in range(k)]
    for c in range(k):
        p=next(i for i in range(c,k) if (aug[i][0]>>c)&1)
        aug[c],aug[p]=aug[p],aug[c]
        for i in range(k):
            if i!=c and (aug[i][0]>>c)&1: aug[i]=(aug[i][0]^aug[c][0],aug[i][1]^aug[c][1])
    return [a[1] for a in aug]
def recoordk(Tc,L,Mrows):
    k=len(L); Mi=invk(Mrows,k); Lm=sum(1<<i for i in L); out=set()
    img=[sum(1<<L[a] for a in range(k) if (Mi[j]>>a)&1) for j in range(k)]
    for m in Tc:
        P={m&~Lm}
        for j in range(k):
            if (m>>L[j])&1: P=mul(P,lin(img[j]))
        for x in P: xor(out,x)
    return out
def test(forms6):
    Tc,L=coordinatise(Torig,forms6)
    M6=[sum(((f>>L[a])&1)<<a for a in range(6)) for f in [__import__('functools').reduce(lambda v,_:v,[0],f) for f in forms6]] if False else None
    # coordinates of each form in the reduced basis: need the form reduced modulo nothing: use pivot bits after expressing in basis
    piv={}
    for v in forms6:
        w=v
        while w:
            h=w.bit_length()-1
            if h in piv: w^=piv[h]
            else: piv[h]=w; break
    for h in sorted(piv):
        for g in piv:
            if g!=h and (piv[g]>>h)&1: piv[g]^=piv[h]
    rows=[sum(((f>>L[a])&1)<<a for a in range(6)) for f in forms6]
    Tn=recoordk(Tc,L,rows); Lm=sum(1<<i for i in L)
    D0=[set() for _ in range(6)]; T2=set(); T3=set()
    for m in Tn:
        c=bin(m&Lm).count('1')
        if c==1: xor(D0[L.index((m&Lm).bit_length()-1)],m&~Lm)
        elif c==2: T2.add(m)
        elif c==3: T3.add(m)
    S=dict(L=L,Lm=Lm,Wv=[i for i in range(13) if not (Lm>>i)&1],D0=D0,T2=T2,T3=T3,Tn=Tn)
    z=set()
    for i in range(3):
        for x in mul(D0[2*i],D0[2*i+1]): xor(z,x)
    if z: return 'o0'
    unk,r=order1(S)
    if r is None: return 'o1'
    s_,Q=sat2(Tn,L,10,'bn%s'%TAG)
    if s_=='s UNSATISFIABLE': return 'UNSAT'
    if s_=='s SATISFIABLE': return ('SAT',dict(forms=forms6,L=L,Tn=sorted(Tn),Q=Q))
    return 'UNK'
if __name__=='__main__':
    budget=float(sys.argv[1]); start=int(sys.argv[2]); step=int(sys.argv[3]); TAG=sys.argv[4]; sf='r90d_%s.json'%TAG
    R4=json.load(open('r81_reps.json'))
    st={'rep':start,'cand':0,'o0':0,'o1':0,'UNSAT':0,'SAT':0,'UNK':0,'hits':[],'unk':[]}
    if os.path.exists(sf): st=json.load(open(sf))
    t0=time.time()
    while st['rep']<len(R4) and time.time()-t0<budget:
        B=R4[st['rep']]; out,Lp,free=cands_for(B)
        piv=echelon(B); rb=[piv[h] for h in Lp]          # reduced basis vectors, pivot order
        for c,M,g,zs in out:
            forms4=[]
            for a in range(4):
                v=0
                for j in range(4):
                    if (M[a]>>j)&1: v^=rb[j]
                forms4.append(v)
            for z0 in zs:
                for kc in range(16):
                    z=z0
                    for j in range(4):
                        if (kc>>j)&1: z^=rb[j]
                    r=test(forms4+[1<<10,z]); st['cand']+=1
                    if isinstance(r,tuple): st['SAT']+=1; st['hits'].append(r[1])
                    else:
                        st[r]+=1
                        if r=='UNK': st['unk'].append((st['rep'],c,z))
        st['rep']+=step
        json.dump(st,open(sf+'.tmp','w')); os.replace(sf+'.tmp',sf)
    print(TAG,'rep',st['rep'],'of',len(R4),{k:st[k] for k in ('cand','o0','o1','UNSAT','SAT','UNK')},'%.0fs'%(time.time()-t0),flush=True)
