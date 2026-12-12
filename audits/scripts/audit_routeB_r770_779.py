#!/usr/bin/env python3
"""Audit run 185: proofs/STATUS_ROUTE_B_CLAUDE.md rounds 770 to 779 (R175 to R178, explicit points of rounds 774, 777).
Standard library only (the repository scripts r774_explicit.py, r777_explicit.py need sympy; reimplemented here with
fractions). Usage: python3 audits/scripts/audit_routeB_r770_779.py"""
import pickle, itertools, os
from fractions import Fraction as R
S22=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','experiments','s22')
def outer(b,c): return [[b[i]*c[j] for j in range(3)] for i in range(3)]
def madd(X,Y,s=1): return [[X[i][j]+s*Y[i][j] for j in range(3)] for i in range(3)]
Z0=[[0]*3 for _ in range(3)]
def M(H,B,C,g):
    X=Z0
    for x in H:
        if x[0]==g: X=madd(X,outer(B[x[1]],C[x[2]]))
    return X
def isdiag(X): return all(X[i][j]==0 for i in range(3) for j in range(3) if i!=j)
def patok(B,C,pat):
    return all((B[v][i]!=0)==bool(pat[('b',v,i)]) for v in B for i in range(3)) and \
           all((C[u][i]!=0)==bool(pat[('c',u,i)]) for u in C for i in range(3))

# ---- T1: round 774 explicit point (dump 0, circuit subsystem) ----
H,q,circ,pat,sdr,r=pickle.load(open(os.path.join(S22,'r773_dump_0.pkl'),'rb'))
b1_0,b1_1,g0,g2,d2,N1,lam,c20,c21,b3_2=R(1),R(2),R(1),R(3),R(5),R(7),R(2),R(1),R(4),R(1)
b1=[b1_0,b1_1,0]; b3=[-(g2/d2)*b1_0,-(g2/d2)*b1_1,b3_2]; b0=[-lam*b3[0],-N1*b3[1],-lam*b3[2]]
N2=(g2/d2)*(lam-N1)*c20/g0
c3=[g0,0,g2]; c0=[0,0,d2]; c2=[c20,c21,0]; c1=[lam*c20,lam*c21,0]
v0=(N1-lam)*b3[0]; u0=-v0*d2/g2; b2=[u0-N1*b1_0,-N1*b1_1,0]
B={0:b0,1:b1,2:b2,3:b3}; C={0:c0,1:c1,2:c2,3:c3}
X1=madd(M(H,B,C,1),M(H,B,C,0),N1); X2=madd(M(H,B,C,2),M(H,B,C,0),N2); M3=M(H,B,C,3)
I=lambda X:[[int(e) for e in row] for row in X]
print("T1 round 774: pattern ok",patok(B,C,pat),"; N2 =",N2,"; D1 =",I(X1),"; D2 =",I(X2),"; M3 =",I(M3),
      "; M3[1][0] = (lam - N1) b1[1] c2[0]:",M3[1][0]==(lam-N1)*b1[1]*c2[0])
assert patok(B,C,pat) and I(X1)==[[5,0,0],[0,0,0],[0,0,25]] and I(X2)==[[-3,0,0],[0,24,0],[0,0,-15]]
assert X1[sdr[1]][sdr[1]]!=0 and X2[sdr[2]][sdr[2]]!=0 and not isdiag(M3)

# ---- T2: round 777 explicit point (relaxation without independence) ----
H7,q7,circ7,pat7,sdr7,r7,oth7=pickle.load(open(os.path.join(S22,'r777_dump_4_171_1.pkl'),'rb'))
c0=[R(1),R(1),R(0)]; c3=[R(1),R(-1),R(0)]; s=t=R(1); al=R(2)
# [b3 b0] on coordinates 0,1 with b3.c0 = s, b0.c3 = t, b3.c3 = b0.c0 = 0
b3=[R(1,2),R(1,2),R(0)]; b0=[R(1,2),R(-1,2),R(0)]
g1=R(1); g2_=-g1*b3[1]/b0[1]; w=[g2_*b0[i]+g1*b3[i] for i in range(3)]; om=w[0]
N1=R(3); N2=N1*g2_/g1
b1=[-N1*om/g1,R(0),R(5)]; b2=[-al*x for x in b1]
c1=[al*c0[i]+(g1 if i==2 else 0) for i in range(3)]; c2=[al*c3[i]+(g2_ if i==2 else 0) for i in range(3)]
B={0:b0,1:b1,2:b2,3:b3}; C={0:c0,1:c1,2:c2,3:c3}
D1=madd(M(H7,B,C,1),M(H7,B,C,0),N1); D2=madd(M(H7,B,C,2),M(H7,B,C,0),N2); M3=M(H7,B,C,3)
print("T2 round 777: pattern ok",patok(B,C,pat7),"; D1 =",I(D1),"; D2 =",I(D2),"; M3 =",I(M3),
      "; all diagonal:",isdiag(D1) and isdiag(D2) and isdiag(M3),"; D1 = (N1/N2) D2:",madd(D1,D2,-N1/N2)==Z0)
assert patok(B,C,pat7) and isdiag(D1) and isdiag(D2) and isdiag(M3) and madd(D1,D2,-N1/N2)==Z0

# ---- T3: exhaustive search over F_3 on the pattern supports ----
def search(Hs,pat,groups_circ,group_other,p=3):
    """all points over F_p with the exact zero pattern, N1, N2 nonzero, D_1, D_2 and the non-circuit M diagonal.
    returns (number of such points, number with M_other != 0, number with M_other != 0 and D1, D2 independent)"""
    nz=list(range(1,p))
    def vecs(kind,v):
        sup=[i for i in range(3) if pat[(kind,v,i)]]
        for vals in itertools.product(nz,repeat=len(sup)):
            x=[0,0,0]
            for i,a in zip(sup,vals): x[i]=a
            yield x
    def Mg(B,C,g):
        X=[[0]*3 for _ in range(3)]
        for x in Hs:
            if x[0]==g:
                b=B[x[1]]; c=C[x[2]]
                for i in range(3):
                    if b[i]:
                        for j in range(3): X[i][j]=(X[i][j]+b[i]*c[j])%p
        return X
    off=[(i,j) for i in range(3) for j in range(3) if i!=j]
    tot=nzero=indep=0
    g1,g2=groups_circ
    for cs in itertools.product(*[list(vecs('c',u)) for u in range(4)]):
        C=dict(enumerate(cs))
        for bs in itertools.product(*[list(vecs('b',v)) for v in range(4)]):
            B=dict(enumerate(bs))
            M3=Mg(B,C,group_other)
            if any(M3[i][j] for i,j in off): continue
            M0=Mg(B,C,0); M1=Mg(B,C,g1); M2=Mg(B,C,g2)
            for N1 in nz:
                if any((M1[i][j]+N1*M0[i][j])%p for i,j in off): continue
                for N2 in nz:
                    if any((M2[i][j]+N2*M0[i][j])%p for i,j in off): continue
                    tot+=1
                    if any(M3[i][i] for i in range(3)):
                        nzero+=1
                        d1=[(M1[i][i]+N1*M0[i][i])%p for i in range(3)]; d2=[(M2[i][i]+N2*M0[i][i])%p for i in range(3)]
                        dep=any(all((a*x+b*y)%p==0 for x,y in zip(d1,d2)) for a in range(p) for b in range(p) if (a,b)!=(0,0))
                        if not dep: indep+=1
    return tot,nzero,indep
print("T3 F_3, dump 0 (R175): (points with D1, D2, M3 diagonal; with M3 != 0; with M3 != 0 and D1, D2 independent) =",
      search(H,pat,(1,2),3))
print("T3 F_3, r777 pattern (R177, R178): same triple =",search(H7,pat7,(1,2),3))
H8,q8,circ8,pat8,sdr8,r8,oth8=pickle.load(open(os.path.join(S22,'r778_dump_4_171_1.pkl'),'rb'))
print("T3 F_3, r778 pattern (R178, infeasible outright): same triple =",search(H8,pat8,(1,2),3))
