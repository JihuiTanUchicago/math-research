# r353.py: two-class (and three-class) problem (star) over F_2 by CryptoMiniSat with prescribed dimensions.
# usage: python3 r353.py p "d0,d1,..." "n0,n1,..." ["w0,w1,..."] [time]
# u[i,j,c] = sum_k al[i][j][k] be[i][k][c]  (row space U_i of dim <= d_i),  v[i,j,c] = sum_k ga[j][i][k] de[j][k][c],
# optional third class indexed by s = i + 2j;  requirement: u + v (+ w) = [c == i + j].
import sys,time
import pycryptosat
A=[x for x in sys.argv[1:] if x!="-v"]; p=int(A[0]); d=[int(x) for x in A[1].split(',')]; n=[int(x) for x in A[2].split(',')]
w=[int(x) for x in A[3].split(',')] if len(A)>3 and ',' in A[3] else None
TL=float(A[-1]) if len(A)>3 and ',' not in A[-1] else 120
if len(d)==1: d=d*p
if len(n)==1: n=n*p
S=pycryptosat.Solver(threads=1,time_limit=TL); nv=[0]
def new(): nv[0]+=1; return nv[0]
def AND(x,y):
    z=new(); S.add_clause([-z,x]); S.add_clause([-z,y]); S.add_clause([z,-x,-y]); return z
al=[[[new() for k in range(d[i])] for j in range(p)] for i in range(p)]; be=[[[new() for c in range(p)] for k in range(d[i])] for i in range(p)]
ga=[[[new() for k in range(n[j])] for i in range(p)] for j in range(p)]; de=[[[new() for c in range(p)] for k in range(n[j])] for j in range(p)]
if w:
    if len(w)==1: w=w*p
    ka=[[[new() for k in range(w[s])] for i in range(p)] for s in range(p)]; la=[[[new() for c in range(p)] for k in range(w[s])] for s in range(p)]
for i in range(p):
    for j in range(p):
        for c in range(p):
            ts=[AND(al[i][j][k],be[i][k][c]) for k in range(d[i])]+[AND(ga[j][i][k],de[j][k][c]) for k in range(n[j])]
            if w:
                s=(i+2*j)%p; ts+=[AND(ka[s][i][k],la[s][k][c]) for k in range(w[s])]
            if ts: S.add_xor_clause(ts,c==(i+j)%p)
            elif c==(i+j)%p: print('trivially infeasible'); sys.exit()
t0=time.time(); sat,sol=S.solve()
print('p',p,'d',d,'n',n,'w',w,'cost',sum(d)+sum(n)+(sum(w) if w else 0),'->',{True:'SAT',False:'UNSAT',None:'UNKNOWN'}[sat],'%.1fs'%(time.time()-t0),flush=True)
if sat and '-v' in sys.argv:
    for i in range(p): print('U',i,[''.join(str(int(sol[be[i][k][c]])) for c in range(p)) for k in range(d[i])])
    for j in range(p): print('V',j,[''.join(str(int(sol[de[j][k][c]])) for c in range(p)) for k in range(n[j])])
