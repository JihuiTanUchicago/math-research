# Round 68: all 4-dim killers of T_{C5} via 3-dim subspaces <a,b,c> and a linear solve for d.
# Canonical enumeration: a < b are the two smallest elements of the 3-space, c the smallest
# element outside <a,b>.  Resumable: state in r68_state.json.
import itertools, json, time, sys, os
N=10
edges=[(0,1),(1,2),(2,3),(3,4),(4,0)]
T=[(1<<i)|(1<<j)|(1<<(5+k)) for k,(i,j) in enumerate(edges)]
q4={sum(1<<i for i in c):n for n,c in enumerate(itertools.combinations(range(N),4))}
def mul_lin(poly,form):
    out=set(); f=form
    while f:
        b=f&-f; f^=b
        for m in poly:
            if not m&b:
                x=m|b
                if x in out: out.discard(x)
                else: out.add(x)
    return out
def subst(poly,p,form):   # replace variable p by linear form `form` (not containing p)
    pb=1<<p; out=set()
    for m in poly:
        if m&pb:
            if form:
                for x in mul_lin({m^pb},form):
                    if x in out: out.discard(x)
                    else: out.add(x)
        else:
            if m in out: out.discard(m)
            else: out.add(m)
    return out
state={'a':1,'killers4':[]}
if os.path.exists('r68_state.json'): state=json.load(open('r68_state.json'))
found=set(tuple(k) for k in state['killers4'])
t0=time.time(); a0=state['a']; triples=0; a=a0
budget=float(sys.argv[1]) if len(sys.argv)>1 else 240
Tset=set(T)
while a<(1<<N):
    if time.time()-t0>budget: break
    pa=a.bit_length()-1
    Ta=subst(Tset,pa,a^(1<<pa))
    for b in range(a+1,1<<N):
        if (a^b)<b: continue
        b2=b^a if (b>>pa)&1 else b
        pb=b2.bit_length()-1
        Tab=subst(Ta,pb,b2^(1<<pb))
        if not Tab: continue
        pm=(1<<pa)|(1<<pb)
        for c in range(b+1,1<<N):
            if (c^a)<c or (c^b)<c or (c^a^b)<c: continue
            c2=c
            if (c2>>pa)&1: c2^=a
            if (c2>>pb)&1: c2^=b2
            pcb=c2.bit_length()-1
            Tabc=subst(Tab,pcb,c2^(1<<pcb))
            triples+=1
            if not Tabc: continue           # a known 3-dim killer
            piv={}
            skip=pm|(1<<pcb)
            for k in range(N):
                bit=1<<k
                if skip&bit: continue
                v=0
                for m in Tabc:
                    if not m&bit: v^=1<<q4[m|bit]
                cmb=bit
                while v:
                    h=v.bit_length()-1
                    if h in piv: v^=piv[h][0]; cmb^=piv[h][1]
                    else: piv[h]=(v,cmb); break
                if v==0:
                    # canonical reduced basis of <a,b,c,cmb>
                    pv={}
                    for x in (a,b,c,cmb):
                        while x:
                            h=x.bit_length()-1
                            if h in pv: x^=pv[h]
                            else: pv[h]=x; break
                    for h in sorted(pv):
                        for g2 in pv:
                            if g2!=h and (pv[g2]>>h)&1: pv[g2]^=pv[h]
                    found.add(tuple(sorted(pv.values())))
    a+=1
state={'a':a,'killers4':[list(k) for k in found]}
json.dump(state,open('r68_state.json','w'))
print('a from',a0,'to',a,'(of 1023); triples this run',triples,'; distinct 4-dim killers so far',len(found),'time %.0fs'%(time.time()-t0),'DONE' if a>=(1<<N) else 'PARTIAL')
