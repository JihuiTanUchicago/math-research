# Round 78f: all 192 forms for f = u2: pairings g (24) x non-symmetric shifts t (8).  Order two JOINT with T^(3).
import json, time, sys, itertools
import numpy as np
exec(open('r78b.py').read().split("\nif __name__=='__main__':")[0])
def adapted_t(g,t):
    S=adapted(g); L=S['L']
    # shift: old l_i = l_i' + sum_j t_ij m_j   (t given as 3 masks over j)
    out=set()
    for m in S['Tn']:
        P={m&~sum(1<<NV[j] for j in range(3))}
        for j in range(3):
            if (m>>NV[j])&1:
                form=(1<<NV[j])|sum(1<<LV[i] for i in range(3) if (t[j]>>i)&1)
                P=mul(P,lin(form))
        for x in P: xor(out,x)
    Lm=S['Lm']; D0=[set() for _ in range(6)]; T2=set(); T3=set()
    for m in out:
        c=bin(m&Lm).count('1'); assert c>=1
        if c==1: xor(D0[L.index((m&Lm).bit_length()-1)],m&~Lm)
        elif c==2: T2.add(m)
        else: T3.add(m)
    return dict(L=L,Lm=Lm,Wv=S['Wv'],D0=D0,T2=T2,T3=T3,Tn=out,g=g,t=t)
def run2(S,verbose=True):
    L=S['L']; D0=S['D0']
    z=set()
    for i in range(3):
        for x in mul(D0[2*i],D0[2*i+1]): xor(z,x)
    if z: return 'order0-fail'
    unk,r=order1(S)
    if r is None: return 'order1-fail'
    part,basis=r
    Amask=sum(1<<(n+1) for n,(a,c,w) in enumerate(unk) if a&1)
    sig,tau=split_basis(basis,Amask); ns=len(sig); nt=len(tau)
    P0=polys(part,unk,L); PS=[polys(v,unk,L) for v in sig]; PT=[polys(v,unk,L) for v in tau]
    npure=1+ns+ns*(ns-1)//2
    def tix(key):
        if key=='1': return 0
        if key[0]=='s': return 1+key[1]
        if key[0]=='ss':
            j,k=key[1],key[2]; return 1+ns+ (j*(2*ns-j-1))//2 + (k-j-1)
        if key[0]=='t': return npure+key[1]
        return npure+nt+key[1]*nt+key[2]
    pairsL=[(c1,c2) for c1 in range(6) for c2 in range(c1+1,6)]
    eqP={}; eqA={}
    def add(prod,key,tag='2'):
        b=1<<tix(key)
        for m in prod: eqP[(tag,m)]=eqP.get((tag,m),0)^b
    for i in range(3):
        Bp=[P0[2*i]]+[p[2*i] for p in PS]; Ap=[P0[2*i+1]]+[p[2*i+1] for p in PS]
        for k in range(ns+1):
            for k2 in range(ns+1):
                pr=mul(Bp[k],Ap[k2])
                if not pr: continue
                if k==0 and k2==0: key='1'
                elif k==0: key=('s',k2-1)
                elif k2==0 or k==k2: key=('s',k-1)
                else: key=('ss',min(k,k2)-1,max(k,k2)-1)
                add(pr,key)
        for j in range(nt):
            assert not PT[j][2*i+1]
            Tb=PT[j][2*i]
            if not Tb: continue
            for k2 in range(ns+1):
                pr=mul(Tb,Ap[k2])
                if pr: add(pr,('t',j) if k2==0 else ('st',k2-1,j))
        for n,(c1,c2) in enumerate(pairsL):
            mm=(1<<L[c1])|(1<<L[c2])
            for q in D0[2*i]: eqA[('2',mm|q)]=eqA.get(('2',mm|q),0)^(1<<(15*(2*i+1)+n))
            for q in D0[2*i+1]: eqA[('2',mm|q)]=eqA.get(('2',mm|q),0)^(1<<(15*(2*i)+n))
    for m in S['T3']: eqP[('3',m)]=eqP.get(('3',m),0)^1
    for a in range(6):
        for n,(c1,c2) in enumerate(pairsL):
            if a in (c1,c2): continue
            k=('3',(1<<L[a])|(1<<L[c1])|(1<<L[c2])); eqA[k]=eqA.get(k,0)^(1<<(15*a+n))
    keys=set(eqP)|set(eqA)
    piv={}; red=[]
    for k in keys:
        a,pmask=eqA.get(k,0),eqP.get(k,0)
        while a:
            h=a.bit_length()-1
            if h in piv: a^=piv[h][0]; pmask^=piv[h][1]
            else: piv[h]=(a,pmask); break
        if not a and pmask: red.append(pmask)
    piv={}; pure=[]
    for v in red:
        while v>>npure:
            h=v.bit_length()-1
            if h in piv: v^=piv[h]
            else: piv[h]=v; break
        if v and not v>>npure: pure.append(v)
    mixed=list(piv.values())
    pv={}
    for v in pure:
        while v:
            h=v.bit_length()-1
            if h in pv: v^=pv[h]
            else: pv[h]=v; break
    pure=list(pv.values())
    if 1 in pure: return ('dead: 0=1',ns,nt)
    if ns>22: return ('too big',ns,nt)
    M=1<<ns; sg=np.arange(M,dtype=np.uint32)
    bits=[((sg>>k)&1).astype(np.uint8) for k in range(ns)]
    alive=np.ones(M,dtype=bool); pairidx={}; idx=1+ns
    for j in range(ns):
        for k in range(j+1,ns): pairidx[idx]=(j,k); idx+=1
    for v in pure:
        val=np.zeros(M,dtype=np.uint8)
        if v&1: val^=1
        x=v>>1; i=1
        while x:
            if x&1:
                if i<=ns: val^=bits[i-1]
                else:
                    j,k=pairidx[i]; val^=bits[j]&bits[k]
            x>>=1; i+=1
        alive&=(val==0)
        if not alive.any(): break
    surv=np.nonzero(alive)[0]; good=0
    for s in surv:
        s=int(s); eqs=[]
        for v in mixed:
            c=v&1; x=(v>>1)&((1<<ns)-1); c^=bin(x&s).count('1')&1
            y=(v>>(1+ns))&((1<<(ns*(ns-1)//2))-1); i=1+ns
            while y:
                if y&1:
                    j,k=pairidx[i]
                    if (s>>j)&1 and (s>>k)&1: c^=1
                y>>=1; i+=1
            trow=(v>>npure)&((1<<nt)-1); zz=v>>(npure+nt)
            for k in range(ns):
                if (s>>k)&1: trow^=(zz>>(k*nt))&((1<<nt)-1)
            eqs.append((trow<<1)|c)
        if consistent(eqs): good+=1
    return ('enumerated',ns,nt,len(pure),len(surv),good)
if __name__=='__main__':
    ok=[tuple(g) for g in json.load(open('r78_ok.json'))]
    ts=[]
    for bits in range(8):
        ts.append(((bits&1)<<1 | ((bits>>1)&1)<<2, ((bits>>2)&1)<<2, 0))   # strictly upper triangular
    t0=time.time(); stats={}
    for g in ok:
        for t in ts:
            r=run2(adapted_t(g,t))
            key=r if isinstance(r,str) else (r[0],)+tuple(r[1:3])+((r[-1]>0,) if r[0]=='enumerated' else ())
            stats[key]=stats.get(key,0)+1
            if r[0]=='enumerated' and r[-1]>0: print('ALIVE',g,t,r,flush=True)
        if time.time()-t0>250: print('TIME at',g); break
    print(stats,'%.0fs'%(time.time()-t0))
