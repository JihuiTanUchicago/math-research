# Round 78: adapted pairings for f = u2.  Lsp = <u1,u4,p,u2,q,r>; pairs (u1,n1),(u4,n2),(p,n3), n = g(u2,q,r).
import json, time, sys, itertools
exec(open('r77.py').read().split("\nif __name__=='__main__':")[0])
# variables: u1=1,u4=4,p=10 ; N coords: u2=2,q=11,r=12
NV=[2,11,12]; LV=[1,4,10]
def gl3():
    out=[]
    for rows in itertools.product(range(1,8),repeat=3):
        a,b,c=rows
        if a==b or a==c or b==c or a^b==c: continue
        out.append(rows)
    return out
def inv3(rows):
    aug=[(rows[i],1<<i) for i in range(3)]
    for c in range(3):
        p=next(i for i in range(c,3) if (aug[i][0]>>c)&1)
        aug[c],aug[p]=aug[p],aug[c]
        for i in range(3):
            if i!=c and (aug[i][0]>>c)&1: aug[i]=(aug[i][0]^aug[c][0],aug[i][1]^aug[c][1])
    return [a[1] for a in aug]
def adapted(g):
    # m_i = sum_j g[i]_j NV_j ;  old NV_j = sum_i ginv[j]_i m_i ; new variable at index NV[i] is m_i
    gi=inv3(list(g))
    out=set()
    Nm=sum(1<<v for v in NV)
    img=[sum(1<<NV[i] for i in range(3) if (gi[j]>>i)&1) for j in range(3)]
    for m in T:
        P={m&~Nm}
        for j in range(3):
            if (m>>NV[j])&1: P=mul(P,lin(img[j]))
        for x in P: xor(out,x)
    L=[LV[0],NV[0],LV[1],NV[1],LV[2],NV[2]]     # l1,m1,l2,m2,l3,m3 ; D_a multiplies form a ; D_even = B_i, D_odd = A_i
    Lm=sum(1<<i for i in L); Wv=[i for i in range(N) if not (Lm>>i)&1]
    D0=[set() for _ in range(6)]; T2=set(); T3=set()
    for m in out:
        c=bin(m&Lm).count('1')
        assert c>=1
        if c==1: xor(D0[L.index((m&Lm).bit_length()-1)],m&~Lm)
        elif c==2: T2.add(m)
        else: T3.add(m)
    return dict(L=L,Lm=Lm,Wv=Wv,D0=D0,T2=T2,T3=T3,Tn=out,g=g)
def rank(vs):
    piv={}; r=0
    for v in vs:
        while v:
            h=v.bit_length()-1
            if h in piv: v^=piv[h]
            else: piv[h]=v; r+=1; break
    return r
if __name__=='__main__':
    G=gl3(); print('pairings',len(G))
    hist={}; ok=[]
    for g in G:
        S=adapted(g)
        if any(S['D0'][a] for a in (1,3,5)): hist['A0!=0']=hist.get('A0!=0',0)+1
        z=set()
        for i in range(3):
            for x in mul(S['D0'][2*i],S['D0'][2*i+1]): xor(z,x)
        assert not z
        unk,r=order1(S)
        if r is None: hist['order1-fail']=hist.get('order1-fail',0)+1; continue
        part,basis=r
        Amask=sum(1<<(n+1) for n,(a,c,w) in enumerate(unk) if a&1)
        dA=rank([b&Amask for b in basis])
        key=(len(basis),dA); hist[key]=hist.get(key,0)+1; ok.append(g)
    print(hist)
    json.dump(ok,open('r78_ok.json','w'))
