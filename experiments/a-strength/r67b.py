# Round 67: orbits under the dihedral symmetry of C_5, and third-order test (Q^2 = 0) on
# orbit representatives using "enumerate a vertex cover of the interaction graph, solve
# linearly for the rest".
import json, itertools, time, sys
exec(open('r66.py').read().split("t0=time.time(); done=")[0])
def perm_rot(i): return (i+1)%5 if i<5 else 5+((i-5)+1)%5
def perm_ref(i): return (-i)%5 if i<5 else 5+((-(i-5)-1)%5)
def apply(v,f):
    r=0
    for i in range(N):
        if (v>>i)&1: r|=1<<f(i)
    return r
def images(key):
    out=[]
    cur=list(key)
    for refl in (0,1):
        c=[apply(v,perm_ref) for v in cur] if refl else list(cur)
        for k in range(5):
            out.append(tuple(sorted(rref(c).values())))
            c=[apply(v,perm_rot) for v in c]
    return out
byL={}
for key,w in surv: byL.setdefault(tuple(sorted(rref(key).values())),[]).append(w)
orbits={}
for L in byL:
    canon=min(images(L)); orbits.setdefault(canon,[]).append(L)
print('survivor Lsp:',len(byL),' orbits:',len(orbits),flush=True)
t0=time.time(); report=[]; found=None
for canon,members in sorted(orbits.items()):
    L=members[0]
    for w in byL[L]:
        if time.time()-t0>240: report.append((L,w,'SKIPPED (time)')); continue
        ps,C,part,null,build,q,P=setup(list(L),w)
        d=len(null)
        Xp=build(part); Ns=[build(n) for n in null]
        base=q(Xp); lin=[P(Xp,Nb)^q(Nb) for Nb in Ns]
        bil=[[P(Ns[b],Ns[c]) if b!=c else 0 for c in range(d)] for b in range(d)]
        act=[b for b in range(d) if lin[b] or any(bil[b])]
        # greedy independent set R in the interaction graph on act
        deg={b:sum(1 for c in act if bil[b][c]) for b in act}
        R=[]; 
        for b in sorted(act,key=lambda x:deg[x]):
            if all(not bil[b][c] for c in R): R.append(b)
        E=[b for b in act if b not in R]
        de=len(E)
        if de>23: report.append((L,w,'cover too large: %d of %d'%(de,len(act)))); continue
        # columns from Q_j^2 = r_k r_l : contribution sum_i w_ij C_i * (r_k r_l) to I2
        extra=[]
        for j in range(4):
            for k,l in itertools.combinations(range(4),2):
                Y=[set(),set(),set(),set()]; Y[j]={(1<<ps[k])|(1<<ps[l])}
                Cs=[set(c) for c in C]
                extra.append(P(Cs,Y))
        gR=[lin[b] for b in R]; val=base
        BE=[[bil[e][b] for b in R] for e in E]; linE=[lin[e] for e in E]
        BEE=[[bil[e][f] for f in E] for e in E]; gE=list(linE)
        def solvable(val,gR):
            piv={}
            for v in gR+extra:
                while v:
                    h=v.bit_length()-1
                    if h in piv: v^=piv[h]
                    else: piv[h]=v; break
            while val:
                h=val.bit_length()-1
                if h not in piv: return False
                val^=piv[h]
            return True
        hit=solvable(val,gR); steps=1
        if not hit:
            for step in range(1,1<<de):
                e=(step&-step).bit_length()-1
                val^=gE[e]
                rowR=BE[e]
                for i in range(len(R)):
                    if rowR[i]: gR[i]^=rowR[i]
                rowE=BEE[e]
                for f in range(de):
                    if rowE[f]: gE[f]^=rowE[f]
                steps+=1
                if solvable(val,gR): hit=True; break
                if (step&0x3FFF)==0 and time.time()-t0>240: break
        complete = hit or steps==(1<<de)
        report.append((L,w,'d=%d active=%d cover=%d %s %s'%(d,len(act),de,'ZERO FOUND' if hit else 'no zero','complete' if complete else 'PARTIAL')))
        if hit: found=(L,w); break
    if found: break
names=['u1','u2','u3','u4','u5','x12','x23','x34','x45','x51']
def show(v): return '+'.join(names[i] for i in range(N) if (v>>i)&1)
for L,w,msg in report: print('<',', '.join(show(x) for x in L),'> w=%d :'%w,msg)
print('time %.0fs'%(time.time()-t0))
json.dump([[list(L),w,msg] for L,w,msg in report],open('r67b_report.json','w'))
