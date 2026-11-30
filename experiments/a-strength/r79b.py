# Round 79b: general 6-dim Lsp pipeline; type B class with dim K1 = 3.
import json, time, sys, itertools
exec(open('r78f.py').read().split("\nif __name__=='__main__':")[0])
Torig=set(T1); Torig.add((1<<10)|(1<<11)|(1<<12))
pairs=list(itertools.combinations(range(6),2))
def coordinatise(P,forms):
    piv={}
    for v in forms:
        while v:
            h=v.bit_length()-1
            if h in piv: v^=piv[h]
            else: piv[h]=v; break
    assert len(piv)==len(forms)
    for h in sorted(piv):
        for g in piv:
            if g!=h and (piv[g]>>h)&1: piv[g]^=piv[h]
    Q=set(P)
    for h,v in piv.items(): Q=subst(Q,h,v)
    return Q,sorted(piv)
def first_order(Tc,L):
    Lm=sum(1<<i for i in L)
    if any(not m&Lm for m in Tc): return None
    C=[set() for _ in L]
    for m in Tc:
        if bin(m&Lm).count('1')==1: xor(C[L.index((m&Lm).bit_length()-1)],m&~Lm)
    prods=[mul(C[j],C[k]) for j,k in pairs]
    monos=sorted(set().union(*prods)); idx={m:i for i,m in enumerate(monos)}
    cols=[sum(1<<idx[m] for m in P) for P in prods]
    basis=[]; ker=[]
    for n,v in enumerate(cols):
        comb=1<<n
        for bv,bc in basis:
            if v&(bv&-bv): v^=bv; comb^=bc
        if v: basis.append((v,comb))
        else: ker.append(comb)
    out=[]
    for s in range(1,1<<len(ker)):
        comb=0
        for i in range(len(ker)):
            if (s>>i)&1: comb^=ker[i]
        pi=[[0]*6 for _ in range(6)]
        for n,(j,k) in enumerate(pairs):
            if (comb>>n)&1: pi[j][k]=pi[k][j]=1
        if rank_alt(pi)==6: out.append((comb,pi))
    return out
def make_S(Tc,L,pi):
    Nr=symp_basis(pi); Ninv=inv_T(Nr)
    Np=[sum(((Ninv[j]>>a)&1)<<j for j in range(6)) for a in range(6)]
    Lm=sum(1<<i for i in L)
    img=[sum(1<<L[a] for a in range(6) if (Np[a]>>j)&1) for j in range(6)]
    out=set()
    for m in Tc:
        P={m&~Lm}
        for j in range(6):
            if (m>>L[j])&1: P=mul(P,lin(img[j]))
        for x in P: xor(out,x)
    Wv=[i for i in range(N) if not (Lm>>i)&1]
    D0=[set() for _ in range(6)]; T2=set(); T3=set()
    for m in out:
        c=bin(m&Lm).count('1')
        if c==1: xor(D0[L.index((m&Lm).bit_length()-1)],m&~Lm)
        elif c==2: T2.add(m)
        elif c==3: T3.add(m)
    return dict(L=L,Lm=Lm,Wv=Wv,D0=D0,T2=T2,T3=T3,Tn=out)
def pipeline(forms):
    Tc,L=coordinatise(Torig,forms)
    fo=first_order(Tc,L)
    if fo is None: return 'notkiller',0,0,0,[]
    n1=0; n2=[]; 
    for comb,pi in fo:
        S=make_S(Tc,L,pi)
        unk,r=order1(S)
        if r is None: continue
        n1+=1
        rr=run2(S)
        if not (isinstance(rr,tuple) and rr[0]=='dead: 0=1'): n2.append((comb,rr))
    return 'ok',len(fo),n1,len(n2),n2
def ann3(K1):
    P,free=modK(T1,K1)
    # linear forms l in span(free) with l*P=0
    sols=[]
    for c in range(1,1<<len(free)):
        l=sum(1<<free[i] for i in range(len(free)) if (c>>i)&1)
        if not mul(P,lin(l)): sols.append(l)
    assert len(sols)==7
    a=sols[0]; b=sols[1]; c=next(s for s in sols if s not in (a,b,a^b))
    assert mul(mul(lin(a),lin(b)),lin(c))==P
    return a,b,c
exec(open('r75.py').read().split("k3=json.load")[0].split("import json, itertools")[1].replace("N=10","pass"))
if __name__=='__main__':
    # sanity: K* + u2 in original variables must reproduce 192 first-order... (f=4: 1344 first order, 192 order one, 0 alive)
    r=pipeline([1<<1,1<<4,(1<<10)|(1<<2),(1<<11)|(1<<3),(1<<12)|(1<<7),1<<2])
    print('sanity K*+u2:',r[:4],flush=True)
    good3=json.load(open('r75_partial.json'))['good3']
    st={'i':0,'fo':0,'o1':0,'alive':[]}
    import os
    if os.path.exists('r79_state.json'): st=json.load(open('r79_state.json'))
    t0=time.time()
    while st['i']<len(good3) and time.time()-t0<float(sys.argv[1]):
        K=good3[st['i']]; B=[K[0],K[1],next(v for v in K if v not in (K[0],K[1],K[0]^K[1]))]
        a,b,c=ann3(B)
        r=pipeline(B+[(1<<10)|a,(1<<11)|b,(1<<12)|c])
        assert r[0]=='ok'
        st['fo']+=r[1]; st['o1']+=r[2]
        if r[3]: st['alive'].append((st['i'],[(cb,list(x) if isinstance(x,tuple) else x) for cb,x in r[4]]))
        st['i']+=1
    json.dump(st,open('r79_state.json','w'))
    print('K1 done',st['i'],'of',len(good3),' first-order forms',st['fo'],' order-one pass',st['o1'],' not dead at order two:',len(st['alive']),'%.0fs'%(time.time()-t0))
