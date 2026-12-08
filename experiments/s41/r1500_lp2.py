"""Round 1500: two-step pivot recursion. For a pivot pair (e, e') with two-step complement C (size n - 4) the recursion is
   P(X_A >= j) >= sum_k Bin(2, q^2)(k) P(X_C >= j - k) for all j (tails of index <= 0 equal 1). LP over distributions
   on pairs maximizes min_j of the margin for each q on a grid. Input: histogram file of r1500_hist2.c."""
import sys, numpy as np
from scipy.optimize import linprog
L=open(sys.argv[1]).read().split('\n'); blocks=[]; i=0
while i<len(L):
    if not L[i].strip(): i+=1; continue
    head=L[i].split(); n=int(head[-1]); i+=1; H=[]
    while L[i]!='END': s,r,c=map(int,L[i].split()); H.append((s,r,c)); i+=1
    i+=1; blocks.append((head[0],n,H))
A=blocks[0]; Cs=blocks[1:]; nA=A[1]; R=max(r for s,r,c in A[2])//2
def tails(H,n,q,R):
    P=[0.0]*(R+3)
    for s,r,c in H: P[r//2]+=c*q**s*(1-q)**(n-s)
    t=[sum(P[j:]) for j in range(R+3)]; return t
worst=(9,0)
for q in [0.01,0.02,0.03,0.04,0.05,0.06,0.07,0.08,0.1,0.12,0.15,0.2,0.3,0.5,0.7,0.9]:
    tA=tails(A[2],nA,q,R); p2=q*q; b=[(1-p2)**2,2*p2*(1-p2),p2*p2]
    M=[]
    for _,n,H in Cs:
        tC=tails(H,n,q,R)
        def T(j): return 1.0 if j<=0 else (tC[j] if j<len(tC) else 0.0)
        M.append([tA[j]-sum(b[k]*T(j-k) for k in range(3)) for j in range(1,R+1)])
    M=np.array(M); m=len(Cs)
    c=np.zeros(m+1); c[-1]=-1
    res=linprog(c,A_ub=np.hstack([-M.T,np.ones((R,1))]),b_ub=np.zeros(R),A_eq=np.hstack([np.ones((1,m)),np.zeros((1,1))]),b_eq=[1],bounds=[(0,None)]*m+[(None,None)])
    val=-res.fun; best_single=max(min(row) for row in M)
    print("q=%.2f: best two-step distribution margin %+.3e; best single pair %+.3e"%(q,val,best_single))
    if val<worst[0]: worst=(val,q)
print("pairs %d; minimum over q of the best margin: %+.3e at q = %.2f"%(len(Cs),worst[0],worst[1]))
