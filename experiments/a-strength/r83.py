# Round 83: the live class.  Lsp = <u0,u1,u2,u3, x+d, u>.
import json, time, sys, random, itertools
exec(open('r79b.py').read().split("\nif __name__=='__main__':")[0])
def forms_for(d): return [1,2,4,8,(1<<10)|d,1<<11]
def info(d):
    Tc,L=coordinatise(Torig,forms_for(d))
    fo=first_order(Tc,L)
    Lm=sum(1<<i for i in L)
    C=[set() for _ in L]
    for m in Tc:
        if bin(m&Lm).count('1')==1: xor(C[L.index((m&Lm).bit_length()-1)],m&~Lm)
    return Tc,L,fo,C
if __name__=='__main__':
    d=1<<5
    Tc,L,fo,C=info(d)
    print('L',L,'forced quadrics',[sorted(c) for c in C])
    print('first-order forms',len(fo))
    alive=[]
    for comb,pi in fo:
        S=make_S(Tc,L,pi); unk,r=order1(S)
        if r is None: continue
        part,basis=r
        Amask=sum(1<<(n+1) for n,(a,c,w) in enumerate(unk) if a&1)
        sig,tau=split_basis(basis,Amask)
        alive.append((comb,len(sig),len(tau)))
    print('order-one pass',len(alive))
    for comb,ns,nt in alive:
        pi=[[0]*6 for _ in range(6)]
        for n,(j,k) in enumerate(pairs):
            if (comb>>n)&1: pi[j][k]=pi[k][j]=1
        print(comb,ns,nt,[''.join(map(str,r)) for r in pi])
