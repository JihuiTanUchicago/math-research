# find all factorizations R = AB for the triangle, classify mixed (both factors in U(x)Y) or not
import itertools
exec(open('r42.py').read().split("tests=")[0])
names=['u1','u2','u3','a','x12','x23','x13']
def show(P): return ' + '.join(''.join(names[i]+' ' for i in range(7) if (m>>i)&1).strip().replace(' ','.') for m in sorted(P))
R,N=RG(3,[(0,1),(1,2),(0,2)])
quads=[(1<<i)|(1<<j) for i,j in itertools.combinations(range(N),2)]
Umask=0b111
mixedq=[q for q in quads if bin(q&Umask).count('1')==1]
found=0; mixed_found=0; ex=None; exm=None
# brute force over A in annihilator, B by linear solve (enumerate B in coset is heavy: just test mixed B separately)
deg6={m:i for i,m in enumerate(sum(1<<k for k in c) for c in itertools.combinations(range(N),6))}
eq=[0]*len(deg6)
for qi,q in enumerate(quads):
    for m in R:
        if m&q==0: eq[deg6[m|q]]^=1<<qi
ns=nullspace([e for e in eq if e],len(quads))
deg4={m:i for i,m in enumerate(sum(1<<k for k in c) for c in itertools.combinations(range(N),4))}
Rv=0
for m in R: Rv|=1<<deg4[m]
def cols(A,qs):
    out=[]
    for q in qs:
        v=0
        for m in A:
            if m&q==0: v^=1<<deg4[m|q]
        out.append(v)
    return out
def solve(colsv,t):
    piv={}
    for i,r in enumerate(colsv):
        c=1<<i
        while r:
            h=r.bit_length()-1
            if h in piv: r^=piv[h][0]; c^=piv[h][1]
            else: piv[h]=(r,c); break
    c=0
    while t:
        h=t.bit_length()-1
        if h not in piv: return None
        t^=piv[h][0]; c^=piv[h][1]
    return c
for c in range(1,1<<len(ns)):
    a=0
    for i in range(len(ns)):
        if (c>>i)&1: a^=ns[i]
    A={quads[i] for i in range(len(quads)) if (a>>i)&1}
    s=solve(cols(A,quads),Rv)
    if s is not None:
        found+=1
        if ex is None: ex=(A,{quads[i] for i in range(len(quads)) if (s>>i)&1})
        if all(q in mixedq for q in A):
            s2=solve(cols(A,mixedq),Rv)
            if s2 is not None:
                mixed_found+=1
                if exm is None: exm=(A,{mixedq[i] for i in range(len(mixedq)) if (s2>>i)&1})
print('A with a cofactor:',found,' mixed:',mixed_found)
print('example A =',show(ex[0])); print('        B =',show(ex[1])); print('check',pmul(*ex)==R)
if exm: print('mixed A =',show(exm[0])); print('mixed B =',show(exm[1])); print('check',pmul(*exm)==R)
