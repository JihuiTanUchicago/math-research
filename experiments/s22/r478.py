# r478.py (round 478): numerical check of step 4 of Theorem rel (unsatisfiable direction), y-degree-1 component.
# Unknowns: linear forms u_i, v_i over the local variables L0 (outputs and guards, no y,z). Condition (y-degree 1 part):
#   sum_i (A_i v_i + B_i u_i)  in  I'  = span{ r'_i * m2 (m2 quadratic in L0) } + span{ g * x : g in G0, x in L0 },
#   G0 = basis of D  +  {p_i a_i, p_i b_i, r_i c_i, r_i d_i}  +  {w^2 : w in L0}.
# Claim (manuscript): every solution has v_i^out = 0 and u_i^out in span(c_i, d_i).  Check: nullspace projected to these
# forbidden coordinates is zero.  D: random 3-dimensional space of output cross quadrics (shape of the real D).
import numpy as np, itertools, random, sys
random.seed(int(sys.argv[2]) if len(sys.argv)>2 else 1)
s=int(sys.argv[1]) if len(sys.argv)>1 else 2
names=[]
for i in range(s): names+= [f'{n}{i}' for n in ['a','b','c','d','p','q','pp','qq','r','s','rr','ss']]
idx={n:k for k,n in enumerate(names)}; L=len(names)
outputs=[n for n in names if n[0] in 'abcd' and n[1:].isdigit()]
cub=list(itertools.combinations_with_replacement(range(L),3)); cidx={m:k for k,m in enumerate(cub)}
def mon(*vs): return tuple(sorted(idx[v] if isinstance(v,str) else v for v in vs))
cols=[]; labels=[]
def addcol(poly,label):  # poly: dict cubic-monomial -> coeff
    cols.append(poly); labels.append(label)
A=[[('p%d'%i,'q%d'%i),('pp%d'%i,'qq%d'%i)] for i in range(s)]
B=[[('r%d'%i,'s%d'%i),('rr%d'%i,'ss%d'%i)] for i in range(s)]
for i in range(s):
    for x in names:
        addcol({mon(g[0],g[1],x):1 for g in A[i]},('v',i,x))   # coefficient of x in v_i
        addcol({mon(g[0],g[1],x):1 for g in B[i]},('u',i,x))   # coefficient of x in u_i
# ideal columns
for i in range(s):
    for m2 in itertools.combinations_with_replacement(range(L),2):
        addcol({tuple(sorted((idx['rr%d'%i],)+m2)):1},('I',))
cross=[(o1,o2) for i in range(s) for o1 in ('a%d'%i,'b%d'%i) for o2 in ('c%d'%i,'d%d'%i)]
D=[]
for _ in range(3):
    D.append({mon(o1,o2):random.choice([-1,1,0]) for (o1,o2) in cross})
G0=list(D)
for i in range(s): G0+= [{mon('p%d'%i,'a%d'%i):1},{mon('p%d'%i,'b%d'%i):1},{mon('r%d'%i,'c%d'%i):1},{mon('r%d'%i,'d%d'%i):1}]
for w in range(L): G0.append({(w,w):1})
for g in G0:
    for x in range(L):
        addcol({tuple(sorted(m+(x,))):c for m,c in g.items() if c},('I',))
M=np.zeros((len(cub),len(cols)))
for j,p in enumerate(cols):
    for m,c in p.items(): M[cidx[m],j]+=c
# nullspace
u_,sv,vt=np.linalg.svd(M,full_matrices=True)
rank=(sv>1e-9*sv[0]).sum(); N=vt[rank:].T
forb=[j for j,l in enumerate(labels) if l[0]=='v' and l[2] in outputs]+\
     [j for j,l in enumerate(labels) if l[0]=='u' and l[2] in outputs and l[2] not in ('c%d'%l[1],'d%d'%l[1])]
proj=np.abs(N[forb,:]).max() if N.shape[1] else 0.0
allowed=[j for j,l in enumerate(labels) if l[0]=='u' and l[2] in ('c%d'%l[1],'d%d'%l[1])]
free_allowed=np.abs(N[allowed,:]).max() if N.shape[1] else 0.0
print('s',s,'unknowns',len(cols),'equations',len(cub),'nullity',N.shape[1],
      '| max |forbidden coordinate| over nullspace basis = %.2e'%proj,'| allowed u_i(c_i,d_i) free: %.2e'%free_allowed)
