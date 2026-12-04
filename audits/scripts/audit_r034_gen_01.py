#!/usr/bin/env python3
"""Auditor script for proofs/R034_GENERALIZATION_01.md (LB34).
Independent of the repository's construct.py / analyze.py (not read).
Exterior algebra over F2 = squarefree commutative algebra; an element is a
frozenset-like Python set of monomials, a monomial is a frozenset of
variables (g, label)."""
import re, sys, itertools
def V(g,i,p): return (g, i % p)
def mul(A,B):
    R=set()
    for m in A:
        for n in B:
            if m & n: continue
            R ^= {m|n}
    return R
def lin(*vs):  # sum of quadratic monomials given as pairs
    R=set()
    for a,b in vs: R ^= {frozenset((a,b))}
    return R
def Qrows(p,rows,lam=2):
    R=set()
    for a in rows:
        for b in range(p):
            R ^= {frozenset((V('x',a,p),V('y',b,p),V('z',a+b,p),V('w',a+lam*b,p)))}
    return R
def AB(p,r,s,b,three=True):
    x=lambda i:V('x',i,p); y=lambda i:V('y',i,p); z=lambda i:V('z',i,p); w=lambda i:V('w',i,p)
    A=lin((x(r),y(b)),(x(r),y(b+s)),(y(b),z(r+s+b)))
    if three: A^=lin((x(r+2*s),w(r+2*b+2*s)))
    B=lin((x(r),y(b)),(x(r),y(b-s)),(x(r),w(r+2*b+2*s)),(x(r+s),w(r+2*b+s)),
          (y(b),z(r+2*s+b)),(z(r+s+b),w(r+2*b+2*s)))
    return A,B
def D(p,h,s):
    R=set()
    for b in range(p):
        R ^= lin((V('y',b,p),V('w',2*b+h+s,p)))
        R ^= lin((V('y',b,p),V('w',2*b+h-s,p)))
    return R
def J(p,s):
    R=set()
    for d in range(p): R ^= lin((V('w',d,p),V('w',d+s,p)))
    return R
def xx(p,i,j): return lin((V('x',i,p),V('x',j,p)))

def identity1(p,r,s):
    L=Qrows(p,[r,r+s,r+2*s])
    R=set()
    for b in range(p):
        A,B=AB(p,r,s,b); R^=mul(A,B)
    R^=mul(xx(p,r,r+s),D(p,r,s)); R^=mul(xx(p,r,r+2*s),D(p,r+3*s,s)); R^=mul(xx(p,r+s,r+2*s),J(p,s))
    return L==R
def identity2(p,r,s):
    L=Qrows(p,[r,r+s]); R=set()
    for b in range(p):
        A,B=AB(p,r,s,b,three=False); R^=mul(A,B)
    R^=mul(xx(p,r,r+s),D(p,r,s))
    return L==R

def construction(p):
    k,e=divmod(p,3); prods=[]
    xfac={}  # key: correction pure factor id -> x-quadric
    for j in range(k):
        r=3*j
        for b in range(p): prods.append(AB(p,r,1,b))
        xfac.setdefault(('D',3*j),set()).symmetric_difference_update(xx(p,r,r+1))
        xfac.setdefault(('D',3*j+3),set()).symmetric_difference_update(xx(p,r,r+2))
        xfac.setdefault(('J',),set()).symmetric_difference_update(xx(p,r+1,r+2))
    if e==2:
        r=3*k
        for b in range(p): prods.append(AB(p,r,1,b,three=False))
        xfac.setdefault(('D',3*k),set()).symmetric_difference_update(xx(p,r,r+1))
    elif e==1:
        a=3*k
        for b in range(p):
            prods.append((lin((V('x',a,p),V('y',b,p))),lin((V('z',a+b,p),V('w',a+2*b,p)))))
    main=len(prods)
    for key,xq in xfac.items():
        prods.append((xq, J(p,1) if key[0]=='J' else D(p,key[1],1)))
    S=set()
    for A,B in prods: S^=mul(A,B)
    return main,len(prods)-main,S==Qrows(p,range(p))

def witness():
    txt=open('experiments/a-strength/r332_Q3_t4_witness.txt').read()
    F={}
    for line in txt.splitlines():
        m=re.match(r'([AB]\d) = (.*)',line)
        if not m: continue
        q=set()
        for t in m.group(2).split(' + '):
            a,i,b,j=re.match(r'([xyzw])(\d)([xyzw])(\d)',t).groups()
            q^=lin(((a,int(i)),(b,int(j))))
        F[m.group(1)]=q
    p=3
    S=set()
    for i in '1234': S^=mul(F['A'+i],F['B'+i])
    print('witness multiplies back to Q_3:',S==Qrows(3,range(3)))
    # type counts
    for n in sorted(F):
        c={}
        for mth in F[n]:
            k=''.join(sorted(v[0] for v in mth),); c[k]=c.get(k,0)+1
        print(' ',n,dict(sorted(c.items())))
    # last three pairs equal formula at r=0,s=1 with b=0,1,2 <-> index 4,3,2
    ok=all(AB(3,0,1,b)==(F['A%d'%(4-b)],F['B%d'%(4-b)]) for b in range(3))
    print('pairs 4,3,2 equal (A_b,B_b), b=0,1,2 at p=3,r=0,s=1:',ok)
    # correction: A1B1 == sum of three generic corrections at p=3
    C=mul(xx(3,0,1),D(3,0,1))^mul(xx(3,0,2),D(3,0,1))^mul(xx(3,1,2),J(3,1))
    P1=mul(F['A1'],F['B1'])
    print('A1B1 equals the generic correction at p=3:',P1==C, ' D_0==D_3 at p=3:',D(3,0,1)==D(3,3,1))
    c={}
    for mth in P1:
        k=''.join(sorted(v[0] for v in mth)); c[k]=c.get(k,0)+1
    print('monomial types of A1B1:',dict(sorted(c.items())))
    # products 2..4: types
    for i in '234':
        c={}
        for mth in mul(F['A'+i],F['B'+i]):
            k=''.join(sorted(v[0] for v in mth)); c[k]=c.get(k,0)+1
        print('monomial types of A%sB%s:'%(i,i),dict(sorted(c.items())))
    # translations (a,b)->(a+u,b+v): labels shift x:u, y:v, z:u+v, w:u+2v
    def tr(q,u,v):
        sh={'x':u,'y':v,'z':u+v,'w':u+2*v}
        return {frozenset((g,(i+sh[g])%3) for g,i in m) for m in q}
    fixprod=[(u,v) for u in range(3) for v in range(3) if tr(P1,u,v)==P1]
    fixlift=[(u,v) for u in range(3) for v in range(3)
             if {frozenset(map(frozenset,(tr(F['A1'],u,v),tr(F['B1'],u,v))))}=={frozenset(map(frozenset,(F['A1'],F['B1'])))}]
    print('translations fixing the quartic A1B1:',fixprod)
    print('translations fixing the unordered pair {A1,B1}:',fixlift)
    # automorphism (a,b,c,d)->(b,a,c,2d): swap x,y; double w labels
    def au(q): 
        f=lambda g,i: {'x':('y',i),'y':('x',i),'z':('z',i),'w':('w',(2*i)%3)}[g]
        return {frozenset(f(g,i) for g,i in m) for m in q}
    print('automorphism image of Q_3 is Q_3:',au(Qrows(3,range(3)))==Qrows(3,range(3)))
    orig={frozenset(map(frozenset,(F['A'+i],F['B'+i]))) for i in '1234'}
    img={frozenset(map(frozenset,(au(F['A'+i]),au(F['B'+i])))) for i in '1234'}
    print('image decomposition differs from the original as a set of pairs:',orig!=img)

if __name__=='__main__':
    witness()
    for p in (3,5,7,11,13):
        ok1=all(identity1(p,r,s) for r in range(p) for s in range(1,p))
        ok2=all(identity2(p,r,s) for r in range(p) for s in range(1,p))
        print('p=%d: identity (1) for all r, s!=0: %s; two-row variant: %s'%(p,ok1,ok2))
    # negative control: wrong index in second correction
    p=5; r=0; s=1
    R=set()
    for b in range(p):
        A,B=AB(p,r,s,b); R^=mul(A,B)
    R^=mul(xx(p,r,r+s),D(p,r,s)); R^=mul(xx(p,r,r+2*s),D(p,r,s)); R^=mul(xx(p,r+s,r+2*s),J(p,s))
    print('negative control (D_r in place of D_{r+3s}, p=5) fails as it should:',R!=Qrows(p,[0,1,2]))
    ps=[5,7,11,13,17,19,23,31]+([37,43] if 'big' in sys.argv else [])
    for p in ps:
        m,c,ok=construction(p)
        k=p//3
        print('p=%d: %d main + %d correction = %d; formula %d; old %d; equals Q_p: %s'%(p,m,c,m+c,(k+1)*p+k+2,(p*p+1)//2,ok))

def lift_check():
    """Lift of a decomposition = sum of A^B in Lambda^2(quadrics) (over F2 this
    is also the symmetric tensor A(x)B+B(x)A). Count translations fixing it."""
    txt=open('experiments/a-strength/r332_Q3_t4_witness.txt').read()
    F={}
    for line in txt.splitlines():
        m=re.match(r'([AB]\d) = (.*)',line)
        if not m: continue
        q=set()
        for t in m.group(2).split(' + '):
            a,i,b,j=re.match(r'([xyzw])(\d)([xyzw])(\d)',t).groups()
            q^=lin(((a,int(i)),(b,int(j))))
        F[m.group(1)]=q
    def wedge(A,B):
        R=set()
        for m in A:
            for n in B:
                if m!=n: R^={frozenset((m,n))}
        return R
    def tr(q,u,v):
        sh={'x':u,'y':v,'z':u+v,'w':u+2*v}
        return {frozenset((g,(i+sh[g])%3) for g,i in m) for m in q}
    def lift(idx,u=0,v=0):
        R=set()
        for i in idx: R^=wedge(tr(F['A'+i],u,v),tr(F['B'+i],u,v))
        return R
    for idx in ('1','234','1234'):
        L0=lift(idx)
        print('translations fixing the lift of products',idx,':',
              [(u,v) for u in range(3) for v in range(3) if lift(idx,u,v)==L0])
if __name__=='__main__' and 'lift' in sys.argv:
    lift_check()
