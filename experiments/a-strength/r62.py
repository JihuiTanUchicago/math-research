# Round 62 (1): all 3-dim subspaces L3 of V = F2^10 with T_{C5} mod L3 = 0.
# For each 2-dim <a,b>: Tbar = T mod <a,b>, then solve Tbar * c = 0 (linear in c).
import itertools, json, time, sys
N=10
edges=[(0,1),(1,2),(2,3),(3,4),(4,0)]
T=[(1<<i)|(1<<j)|(1<<(5+k)) for k,(i,j) in enumerate(edges)]
q4={sum(1<<i for i in c):n for n,c in enumerate(itertools.combinations(range(N),4))}
def mul_lin(poly,form):
    out=set()
    f=form
    while f:
        b=f&-f; f^=b
        for m in poly:
            if not m&b:
                x=m|b
                if x in out: out.discard(x)
                else: out.add(x)
    return out
def tmod(a,b):
    pa=a.bit_length()-1
    if (b>>pa)&1: b^=a
    pb=b.bit_length()-1
    if (a>>pb)&1: a^=b
    A=a^(1<<pa); B=b^(1<<pb)
    out=set()
    for m in T:
        poly={m&~((1<<pa)|(1<<pb))}
        if (m>>pa)&1: poly=mul_lin(poly,A) if A else set()
        if poly and (m>>pb)&1: poly=mul_lin(poly,B) if B else set()
        out^=poly
    return out,pa,pb
t0=time.time(); killers=set(); done=0; total=0; aborted=False
for a in range(1,1<<N):
    if time.time()-t0>245: aborted=True; break
    for b in range(a+1,1<<N):
        c=a^b
        if c<b: continue          # canonical: a < b < a^b
        total+=1
        Tb,pa,pb=tmod(a,b)
        if not Tb:
            killers.add(('2dim',a,b)); continue
        vecs=[]
        for k in range(N):
            if k==pa or k==pb: continue
            bit=1<<k; v=0
            for m in Tb:
                if not m&bit: v^=1<<q4[m|bit]
            vecs.append((v,bit))
        piv={}
        for v,cmb in vecs:
            while v:
                h=v.bit_length()-1
                if h in piv: v^=piv[h][0]; cmb^=piv[h][1]
                else: piv[h]=(v,cmb); break
            if v==0:
                # cmb is a linear form c with Tbar*c = 0
                basis=[]
                for x in (a,b,cmb):
                    for y in basis: x=min(x,x^y)
                    if x: basis.append(x)
                # canonical reduced basis
                red=[]
                for x in sorted(basis,reverse=True):
                    for y in red: x=min(x,x^y)
                    red.append(x)
                # full reduction
                red=sorted(red)
                killers.add(tuple(sorted(set(_ for _ in range(1,8) for _ in [__import__('functools').reduce(lambda u,w:u^w,[red[i] for i in range(len(red)) if (_>>i)&1],0)]))) )
    done=a
print('a values finished',done,'of 1023; 2-dim spaces tested',total,'of 174251; aborted' if aborted else 'complete; spaces tested %d'%total,'time %.0fs'%(time.time()-t0))
three=[k for k in killers if k and k[0]!='2dim']
print('distinct 3-dim killers found:',len(three))
json.dump({'done_a':done,'killers':[list(k) for k in three]},open('r62_killers.json','w'))
names=['u1','u2','u3','u4','u5','x12','x23','x34','x45','x51']
def show(v): return '+'.join(names[i] for i in range(N) if (v>>i)&1)
for k in sorted(three)[:12]:
    # print a small basis: the three smallest independent elements
    b=[]; 
    for x in k:
        y=x
        for z in b: y=min(y,y^z)
        if y: b.append(x)
        if len(b)==3: break
    print('  <',', '.join(show(x) for x in b),'>')
