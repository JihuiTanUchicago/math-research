import sys,json,subprocess
sys.argv=['r192.py','prism','none']
exec(open('r192.py').read())
edges=G['prism']; nv=6; ne=9; n=15
H=json.load(open('r192_prism_hits.json'))
target=sorted(span([1,16,4|32]))[1:]
cand=[x for x in H if x[0]==target]; print('hits on <u0,u4,u2+u5>:',len(cand))
Sm,h,nn=cand[0]
for S,Q,cols,F,ab in setup(nv,edges):
    if sorted(S)[1:]==Sm: break
kb=basis_of(S,nv); NB=complete(kb,nv); inv=invert(NB,nv)
yb=ab+[nn]; XB=complete(yb,ne); xinv=invert(XB,ne)
N,slots,T=instance(Q,yb,h,ne,nv)
open('sat/c_r196.q','w').write('%d '%N+' '.join(map(str,slots))+' %d '%len(T)+' '.join(map(str,T))+'\n')
o=subprocess.run(['sat/cdcl4','-q','sat/c_r196.q','10'],capture_output=True,text=True).stdout
bits=' '.join(l[1:] for l in o.split('\n') if l.startswith('v')).split()
pairs=[(1<<i)|(1<<j) for i in range(n) for j in range(i+1,n)]; nq=len(pairs); val=[c=='1' for c in bits[0]]
Qd=[{pairs[k] for k in range(nq) if val[nq*i+k]} for i in range(6)]
# new variable -> old linear form (set of old single-variable masks). old vars: x_e = bit e, u_v = bit ne+v
def matinv(rows,k):   # rows[i] = mask over k columns ; returns inverse rows
    return invert(rows,k) if False else None
# inv[v]: old u_v = sum_j in inv[v] U_j  => U_j = NB[j] as old mask? check: NB[j] is new basis vector j in old coords, forms transform dually; solve directly
def solve(invl,k):
    # find for each j the old mask m_j with: sum_{v in m_j} invl[v] = e_j
    out=[]
    for j in range(k):
        for m in range(1<<k):
            x=0
            for v in range(k):
                if m>>v&1: x^=invl[v]
            if x==1<<j: out.append(m); break
    return out
Uold=solve(inv,nv)            # U_j = sum_{v in Uold[j]} u_v
Xold=solve(xinv,ne)           # X_j = sum_{e in Xold[j]} x_e
# resub: U_j -> sum_k h[j][k] L_k for j<3 ; so L = h^{-1} U ; find L_k as combination of U_j
hrows=[sum(((h>>(3*j+k))&1)<<k for k in range(3)) for j in range(3)]   # U_j = sum_k in hrows[j] L_k
Lc=solve(hrows,3)             # L_k = sum_{j in Lc[k]} U_j
form={}
for k in range(3):
    m=0
    for j in range(3):
        if Lc[k]>>j&1: m^=Uold[j]
    form[ne+k]={1<<(ne+v) for v in range(nv) if m>>v&1}
for j in range(3,6): form[ne+j]={1<<(ne+v) for v in range(nv) if Uold[j]>>v&1}
for j in range(ne): form[j]={1<<e for e in range(ne) if Xold[j]>>e&1}
def sub(P):
    R=set()
    for mono in P:
        t={0}
        for i in range(n):
            if mono>>i&1: t=pm(t,form[i])
        R^=t
    return R
TG=set()
for e,(v,w) in enumerate(edges): TG^={(1<<e)|(1<<(ne+v))|(1<<(ne+w))}
Lf=[form[slots[2*i]] for i in range(3)]; Yf=[form[slots[2*i+1]] for i in range(3)]
B=[sub(Qd[2*i]) for i in range(3)]; A=[sub(Qd[2*i+1]) for i in range(3)]
Lsum=set(); Ssum=set()
for i in range(3): Lsum^=pm(Lf[i],B[i])^pm(Yf[i],A[i]); Ssum^=pm(A[i],B[i])
print('ORIGINAL variables: (L) equals T_prism:',Lsum==TG,'| (S) = 0:',not Ssum)
nmv=['x%d%d'%e for e in edges]+['u%d'%v for v in range(nv)]
def show(P): return ' + '.join(''.join(nmv[i]+' ' for i in range(n) if m>>i&1).strip().replace(' ','.') for m in sorted(P)) or '0'
out=[]
for i in range(3):
    s='pair %d: (a(%s) + %s) * (a(%s) + %s)'%(i+1,show(Lf[i]),show(A[i]),show(Yf[i]),show(B[i])); print(s); out.append(s)
json.dump({'K_U':Sm,'h':h,'n':nn,'pairs':out},open('r196_prism_rank2.json','w'))
