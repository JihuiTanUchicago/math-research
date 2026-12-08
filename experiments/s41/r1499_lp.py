"""Round 1499: best pivot distribution per t (LP). For each dumped graph and t on a grid, maximize
   min_j sum_e w_e F_j^e(t) over the simplex, F_j^e(t) = sum_m c^e(j,m) t^m / (1+t)^N. Negative optimum means no
   distribution of single pivots makes the one-step recursion hold at that q = t/(1+t)."""
import sys, numpy as np
from scipy.optimize import linprog
L=open(sys.argv[1]).read().split('\n'); i=0; gi=0
while i<len(L):
    if not L[i].startswith('GRAPH'): i+=1; continue
    N,R,ne=map(int,L[i].split()[1:]); i+=1; C=[]
    for e in range(ne):
        i+=1; rows=[]
        for j in range(R): rows.append(list(map(int,L[i].split()))); i+=1
        C.append(rows)
    C=np.array(C,dtype=float)  # ne x R x (N+1)
    worst=(1e9,None)
    for t in [0.002*k for k in range(1,51)]+[0.1*k for k in range(1,101)]:
        pw=np.array([t**m for m in range(N+1)])/(1+t)**N
        F=C@pw   # ne x R
        # variables w (ne) and s; maximize s s.t. sum_e w_e F[e,j] >= s, sum w = 1, w >= 0
        c=np.zeros(ne+1); c[-1]=-1
        A=np.hstack([-F.T, np.ones((R,1))]); b=np.zeros(R)
        Aeq=np.hstack([np.ones((1,ne)),np.zeros((1,1))]); beq=[1]
        res=linprog(c,A_ub=A,b_ub=b,A_eq=Aeq,b_eq=beq,bounds=[(0,None)]*ne+[(None,None)])
        val=-res.fun
        if val<worst[0]: worst=(val,t)
    print("graph %d: N=%d rank=%d edges=%d; min over t of the best-distribution margin = %.3e at t = %.3f (q = %.4f)"%(gi,N,2*R,ne,worst[0],worst[1],worst[1]/(1+worst[1])))
    gi+=1
