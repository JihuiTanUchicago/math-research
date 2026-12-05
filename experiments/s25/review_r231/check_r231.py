# Independent referee check of R231 (real subrank >= 2 criterion).
import numpy as np, itertools
from scipy.optimize import minimize
rng = np.random.default_rng(231)

def cayley(a):  # Cayley hyperdeterminant, explicit formula
    return (a[0,0,0]**2*a[1,1,1]**2 + a[0,0,1]**2*a[1,1,0]**2 + a[0,1,0]**2*a[1,0,1]**2 + a[1,0,0]**2*a[0,1,1]**2
      - 2*(a[0,0,0]*a[0,0,1]*a[1,1,0]*a[1,1,1] + a[0,0,0]*a[0,1,0]*a[1,0,1]*a[1,1,1] + a[0,0,0]*a[0,1,1]*a[1,0,0]*a[1,1,1]
           + a[0,0,1]*a[0,1,0]*a[1,0,1]*a[1,1,0] + a[0,0,1]*a[0,1,1]*a[1,1,0]*a[1,0,0] + a[0,1,0]*a[0,1,1]*a[1,0,1]*a[1,0,0])
      + 4*(a[0,0,0]*a[0,1,1]*a[1,0,1]*a[1,1,0] + a[0,0,1]*a[0,1,0]*a[1,0,0]*a[1,1,1]))

def pencil_disc(a):
    S1, S2 = a[:,:,0], a[:,:,1]
    A_ = np.linalg.det(S1); C_ = np.linalg.det(S2)
    B_ = S1[0,0]*S2[1,1] + S2[0,0]*S1[1,1] - S1[0,1]*S2[1,0] - S2[0,1]*S1[1,0]
    return B_**2 - 4*A_*C_

# (b) Delta = discriminant of slice pencil
err = max(abs(cayley(x) - pencil_disc(x)) for x in rng.standard_normal((2000,2,2,2)))
print("(b) max |Cayley - pencil disc| =", err)

# (a) Delta>0 => GL-equivalent to <2> (explicit reduction via real roots of pencil)
bad = 0; cnt = 0
for _ in range(2000):
    S = rng.standard_normal((2,2,2))
    if pencil_disc(S) <= 1e-6: continue
    cnt += 1
    S1, S2 = S[:,:,0], S[:,:,1]
    a = np.linalg.det(S1); C_ = np.linalg.det(S2)
    b = S1[0,0]*S2[1,1] + S2[0,0]*S1[1,1] - S1[0,1]*S2[1,0] - S2[0,1]*S1[1,0]
    # roots in (s,t) of a s^2 + b s t + C t^2
    roots = [r for r in np.roots([a, b, C_])]   # s/t ratios (a != 0 generically)
    R = [np.real(r)*S1 + S2 for r in roots]
    U = []; V = []
    for Ri in R:
        u, s, vt = np.linalg.svd(Ri); assert s[1] < 1e-8*max(1,s[0]); U.append(u[:,0]*s[0]); V.append(vt[0])
    ok = abs(np.linalg.det(np.array(U))) > 1e-8 and abs(np.linalg.det(np.array(V))) > 1e-8
    bad += (not ok)
print("(a) Delta>0 samples:", cnt, "failures of independent rank-2 decomposition:", bad)

def minors_span(T):
    n1, n2, n3 = T.shape
    forms = []
    for (i,ip) in itertools.combinations(range(n1),2):
        for (j,jp) in itertools.combinations(range(n2),2):
            # quadratic form c -> M_ij M_i'j' - M_ij' M_i'j, M_ij(c) = T[i,j,:].c
            Q = np.outer(T[i,j], T[ip,jp]) - np.outer(T[i,jp], T[ip,j])
            forms.append(((Q+Q.T)/2).ravel())
    if not forms: return 0, None
    F = np.array(forms); U,s,Vt = np.linalg.svd(F)
    r = int((s > 1e-9*max(1,s[0])).sum()) if s.size else 0
    if r == 1:
        Q = Vt[0].reshape(n3,n3); return 1, np.linalg.eigvalsh(Q)
    return r, None

def criterion(T):
    r, ev = minors_span(T)
    if r >= 2: return True
    if r == 1: return ev.max() > 1e-9 and ev.min() < -1e-9
    return False

def search(T, starts=30):
    n1,n2,n3 = T.shape
    def f(x):
        A = x[:2*n1].reshape(2,n1); B = x[2*n1:2*n1+2*n2].reshape(2,n2); C = x[2*n1+2*n2:].reshape(2,n3)
        S = np.einsum('ai,bj,ck,ijk->abc', A, B, C, T)
        nrm = (np.linalg.norm(A)*np.linalg.norm(B)*np.linalg.norm(C))**4
        return -pencil_disc(S)/nrm
    best = -np.inf
    for _ in range(starts):
        x0 = rng.standard_normal(2*(n1+n2+n3))
        res = minimize(f, x0, method='BFGS', options={'maxiter':300})
        best = max(best, -res.fun)
        if best > 1e-6: break
    return best > 1e-6, best

def gl(n): 
    while True:
        g = rng.standard_normal((n,n))
        if abs(np.linalg.det(g)) > 0.1: return g
def act(T):
    n1,n2,n3 = T.shape
    return np.einsum('ai,bj,ck,ijk->abc', gl(n1), gl(n2), gl(n3), T)

tests = []
# C over R in 2x2x2 and embedded in larger formats, randomly transformed: L = R*(c1^2+c2^2), PSD rank 2
for (n1,n2,n3) in [(2,2,2),(3,3,3),(2,4,3),(4,4,4),(3,3,5)]:
    T = np.zeros((n1,n2,n3)); T[0,0,0]=1; T[1,1,0]=1; T[0,1,1]=-1; T[1,0,1]=1
    tests.append(("CoverR-emb%s"%str((n1,n2,n3)), act(T), False))
# 2 x n pencil [[c1,-c2,0],[c2,c1,0]] plus a column making a third: [[c1,-c2,c3],[c2,c1,c4]]
T = np.zeros((2,3,4)); T[0,0,0]=1;T[0,1,1]=-1;T[1,0,1]=1;T[1,1,0]=1;T[0,2,2]=1;T[1,2,3]=1
tests.append(("2x3x4 extended C/R", act(T), True))
# semidefinite rank-3 single form: is it achievable? pencil [[c1, c2],[ -c2, c1 ]] + ... use 2x2 slice M=[[c1, -c2-c3],[c2, c1]]? det = c1^2 + c2^2 + c2 c3 (indefinite). try M=[[c1,-c2],[c2+c3? ]]
M = lambda c: None
# W tensor (Q=1), <2> (Q>=2), indefinite rank-2 single form: M=[[c1,0],[0,c2]] -> c1 c2
W = np.zeros((2,2,2)); W[0,0,1]=W[0,1,0]=W[1,0,0]=1
tests.append(("W", act(W), False))
D = np.zeros((2,2,2)); D[0,0,0]=D[1,1,1]=1
tests.append(("<2>", act(D), True))
# 2x2xn: single minor det M(c) = PSD of rank 3? det [[c1+ i c2 ...]] impossible over R for rank>2? test M=[[c1,-c2],[c2,c1+c3]] -> c1^2+c1c3+c2^2 (PSD? disc) 
T = np.zeros((2,2,3)); T[0,0,0]=1;T[0,1,1]=-1;T[1,0,1]=1;T[1,1,0]=1;T[1,1,2]=1
tests.append(("2x2x3 c1^2+c1c3+c2^2", act(T), None))
for name, T, expect in tests:
    c = criterion(T); s, b = search(T)
    print(f"{name:28s} dimL={minors_span(T)[0]} criterion={c} search={s} (best {b:.3g}) expected={expect} {'OK' if c==s else 'MISMATCH'}")

mism = 0; stats = {True:0, False:0}
for k in range(300):
    n = tuple(rng.integers(2,5,size=3))
    T = rng.integers(-1,2,size=n).astype(float) * (rng.random(n) < 0.3)
    if k % 3 == 0:  # low-rank-ish structured: sum of r rank-1 terms
        r = rng.integers(1,3); T = sum(np.einsum('i,j,k->ijk', *(rng.standard_normal(m) for m in n)) for _ in range(r))
    c = criterion(T); s, _ = search(T, starts=15)
    stats[c] += 1; mism += (c != s)
    if c != s:
        s2,b2 = search(T, starts=400); print('MISMATCH shape',n,'k',k,'criterion',c,'dimL/eig',minors_span(T),'retry search',s2,b2)
print("random/structured:", stats, "mismatches:", mism)
