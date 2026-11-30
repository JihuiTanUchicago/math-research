# Round 85: weight-supported exact search for the pairing (u0,u3),(u1,u),(u2,x').
import itertools, sys, json, time
from fractions import Fraction
exec(open('r84b.py').read().split("allowed=[]")[0])
nonpiv=[c for c in range(NV) if c not in piv]
def cls(v):
    v=v[:]
    for row,c in zip(R,piv):
        if v[c]!=0:
            f=v[c]; v=[a-f*b for a,b in zip(v,row)]
    return tuple(v[c] for c in nonpiv)
T0=vec(Tm[0])
off={}
for i in range(6):
    for m in quad:
        g=cls([a+b-c for a,b,c in zip(vec(m),vec(1<<F[i]),T0)])
        off.setdefault(g,[]).append((i,m))
zero=tuple([Fraction(0)]*len(nonpiv))
neg=lambda g: tuple(-x for x in g)
print('offsets:',len(off),' graded coefficients:',len(off[zero]))
def tovec(Q):  # Q: list of 6 sets
    return Q
def bracket(A,B):
    out=set()
    for i in range(3): out^=pmul(A[2*i],B[2*i+1])
    return out
def Bsym(A,B): return bracket(A,B)^bracket(B,A)
def syz_basis(g):
    vars_=off[g]
    eq={}
    for n,(i,m) in enumerate(vars_):
        fb=1<<F[i]
        if m&fb: continue
        eq[m|fb]=eq.get(m|fb,0)^(1<<n)
    # nullspace
    piv2={}
    for v in eq.values():
        while v:
            h=v.bit_length()-1
            if h in piv2: v^=piv2[h]
            else: piv2[h]=v; break
    hs=sorted(piv2)
    for h in hs:
        for g2 in hs:
            if g2>h and (piv2[g2]>>h)&1: piv2[g2]^=piv2[h]
    free=[n for n in range(len(vars_)) if n not in piv2]
    basis=[]
    for fr in free:
        x=1<<fr
        for h in hs:
            if (piv2[h]>>fr)&1: x|=1<<h
        Q=[set() for _ in range(6)]
        for n,(i,m) in enumerate(vars_):
            if (x>>n)&1: Q[i].add(m)
        assert not lhs(Q)
        basis.append(Q)
    return basis
syz={g:syz_basis(g) for g in off if g!=zero}
syz={g:b for g,b in syz.items() if b}
pairs_g=[g for g in syz if neg(g) in syz and g>neg(g)]
print('nonzero offsets with syzygies:',len(syz),' opposite pairs:',len(pairs_g))
import collections
print('dim table (dim Syz_g, dim Syz_-g): count',dict(collections.Counter((len(syz[g]),len(syz[neg(g)])) for g in pairs_g)))
# the 64 graded solutions
A0=off[zero]
graded=[]
for c in range(1<<len(A0)):
    Q=[set() for _ in range(6)]
    for n,(i,m) in enumerate(A0):
        if (c>>n)&1: Q[i].add(m)
    if lhs(Q)==T: graded.append(Q)
print('graded (L)-solutions:',len(graded))
def qadd(A,B): return [a^b for a,b in zip(A,B)]
def comb(basis,c):
    Q=[set() for _ in range(6)]
    for n,b in enumerate(basis):
        if (c>>n)&1: Q=qadd(Q,b)
    return Q
# (5) span test
span_rows=[]; mono_idx={}
def tobits(P):
    v=0
    for m in P:
        if m not in mono_idx: mono_idx[m]=len(mono_idx)
        v|=1<<mono_idx[m]
    return v
pv={}
def addspan(v):
    while v:
        h=v.bit_length()-1
        if h in pv: v^=pv[h]
        else: pv[h]=v; return
for g in pairs_g:
    for a in syz[g]:
        for b in syz[neg(g)]:
            addspan(tobits(Bsym(a,b)))
def inspan2(v):
    while v:
        h=v.bit_length()-1
        if h in pv: v^=pv[h]
        else: return False
    return True
passed=[k for k,Q in enumerate(graded) if inspan2(tobits(defect(Q)))]
print('(5) span dimension',len(pv),'; graded solutions whose defect lies in the span:',len(passed),'of',len(graded))
for k in passed[:6]: print('   defect',show(defect(graded[k])))
# (3) support {0, +g, -g}
t0=time.time(); found=[]; skipped=0
for g in pairs_g:
    SA,SB=syz[g],syz[neg(g)]
    if len(SA)>len(SB): SA,SB=SB,SA
    if len(SA)>14: skipped+=1; continue
    for k,Q0 in enumerate(graded):
        d0=defect(Q0)
        for ca in range(1<<len(SA)):
            A=comb(SA,ca)
            if bracket(A,A): continue
            if Bsym(Q0,A): continue
            # solve B: Bsym(Q0,B)=0, Bsym(A,B)=d0   (linear), then <B,B>=0
            eq={}
            for n,b in enumerate(SB):
                for m in Bsym(Q0,b): eq[('q',m)]=eq.get(('q',m),0)^(1<<(n+1))
                for m in Bsym(A,b): eq[('a',m)]=eq.get(('a',m),0)^(1<<(n+1))
            for m in d0: eq[('a',m)]=eq.get(('a',m),0)^1
            p3={}; ok=True
            for v in eq.values():
                while v>1:
                    h=v.bit_length()-1
                    if h in p3: v^=p3[h]
                    else: p3[h]=v; break
                if v==1: ok=False; break
            if not ok: continue
            free=[n for n in range(len(SB)) if (n+1) not in p3]
            if len(free)>12: found.append(('big',g,k,ca)); continue
            hs=sorted(p3)
            for cf in range(1<<len(free)):
                x=0
                for t,n in enumerate(free):
                    if (cf>>t)&1: x|=1<<(n+1)
                for h in hs:
                    v=p3[h]
                    if (v&1)^(bin(v&x&~1&~(1<<h)).count('1')&1): x|=1<<h
                Bq=comb(SB,x>>1)
                if not bracket(Bq,Bq):
                    Qf=qadd(qadd(Q0,A),Bq)
                    if lhs(Qf)==T and not defect(Qf): found.append(('SOLUTION',Qf)); break
    if time.time()-t0>200: print('TIME'); break
print('(3) pairs skipped (too big):',skipped,' results:',[f[0] for f in found][:10],'%.0fs'%(time.time()-t0))
for f in found:
    if f[0]=='SOLUTION':
        for i in range(6): print(names[F[i]],':',show(f[1][i]))
        json.dump([sorted(q) for q in f[1]],open('r85_solution.json','w')); break
