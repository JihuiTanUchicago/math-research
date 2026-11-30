import itertools,collections
exec(open('r147.py').read().split("total=0; first=None")[0])
XM=7
def xdeg(Q,d): return {m for m in Q if bin(m&XM).count('1')==d}
def gmap(Q,mu,nu):
    # automorphism g: fixes U, and on X sends the coordinate mu -> mu + nu. Choose x-coordinates: pick pivot bit of mu; g(x_piv) = x_piv + nu, others fixed. Then g(mu)=mu+nu.
    piv=min(mu); R=set()
    for mono in Q:
        if mono&piv: R^=pm({mono^piv},{piv}|set()) ^ pm({mono^piv},nu)
        else: R^={mono}
    return R
stats=collections.Counter(); nsol=0
for s in kill:
    e=sorted(s); KU=[x for x in e if not x&XM]
    if len(KU)!=1: continue           # mixed or split with 1-dim K∩U ; skip killers inside U
    u0=KU[0]
    for (lc,mc) in ((e[0],e[1]),(e[0],e[2]),(e[1],e[2])):
        l,m=lin(lc),lin(mc); A0,B0=particular(l,m)
        lx=[pm(l,{1<<i}) for i in range(6)]; found=0
        for cq in range(64):
            q=lin(cq); Aq=A0^pm(l,q); Bq=B0^pm(m,q)
            for cr in range(0,64,5):
                A=Aq^pm(m,lin(cr)); base=bit(pm(A,Bq)); gens=[bit(pm(A,g)) for g in lx]
                for cp in range(64):
                    v=base
                    for i in range(6):
                        if cp>>i&1: v^=gens[i]
                    if v: continue
                    B=Bq^pm(l,lin(cp)); found+=1
                    # normalise to basis (u0, y): P = a*u0 + A*, Q = a*y + B*
                    if lc==u0: As,Bs,y=A,B,mc
                    elif mc==u0: As,Bs,y=B,A,lc
                    else: As,Bs,y=A^B,B,mc
                    for (Bn,yn) in ((Bs,y),(Bs^As,y^u0)):
                        L=lin(u0); mu=lin(yn&XM); nu=lin(yn&~XM)
                        assert pm(L,Bn)^pm(lin(yn),As)==T and not pm(As,Bn)
                        Ap=gmap(As,mu,nu); Bp=gmap(Bn,mu,nu)
                        A0p=xdeg(Ap,0); B1p=xdeg(Bp,1)
                        okL=(pm(L,B1p)^pm(mu,A0p)==T); okS=not pm(A0p,B1p)
                        stats[(bool(nu),'L holds' if okL else 'L fails','S holds' if okS else 'S fails')]+=1; nsol+=1
                    if found>=40: break
                if found>=40: break
            if found>=40: break
print('solutions tested (with both normalisations):',nsol)
for k,v in sorted(stats.items()): print('  mixed(nu != 0) =',k[0],'|',k[1],'|',k[2],':',v)
