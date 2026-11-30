# Round 58: graded search for a 2-product decomposition of a*T_{C5}.
# Graded ansatz: A_i quadrics in y = (u1..u5, a); B_i = sum_e x_e * (linear form in y).
# Then sum A_i B_i = a T  iff  for every edge e = ij:  a u_i u_j  lies in A_1*Y + A_2*Y
# (Y = linear forms in y).  Triangle: one quadric u2u3 + a u1 works.
import itertools, sys, time
NV=6; a=5
cub=[sum(1<<i for i in c) for c in itertools.combinations(range(NV),3)]; cidx={m:i for i,m in enumerate(cub)}
quad=[sum(1<<i for i in c) for c in itertools.combinations(range(5),2)]   # a-free quadric monomials in u
def gens(Aset):
    out=[]
    for v in range(NV):
        vec=0
        for q in Aset:
            if not (q>>v)&1: vec^=1<<cidx[q|(1<<v)]
        out.append(vec)
    return out
def in_span(vecs,targets):
    piv={}
    for r in vecs:
        while r:
            h=r.bit_length()-1
            if h in piv: r^=piv[h]
            else: piv[h]=r; break
    for t in targets:
        while t:
            h=t.bit_length()-1
            if h not in piv: return False
            t^=piv[h]
    return True
def run(edges,lforms,label,limit=None):
    targets=[1<<cidx[(1<<a)|(1<<i)|(1<<j)] for i,j in edges]
    tabs=[]
    for l in lforms:    # l: bitmask over u variables (linear form)
        tab=[]
        for bits in range(1<<10):
            A={quad[k] for k in range(10) if (bits>>k)&1}
            for i in range(5):
                if (l>>i)&1: A^={(1<<a)|(1<<i)}
            tab.append(gens(A))
        tabs.append(tab)
    found=[]
    if len(lforms)==1:
        for b1 in range(1<<10):
            if in_span(tabs[0][b1],targets): found.append((b1,))
    else:
        for b1 in range(1<<10):
            g1=tabs[0][b1]
            for b2 in range(1<<10):
                if in_span(g1+tabs[1][b2],targets): found.append((b1,b2)); 
            if found and limit: break
    print(label,': solutions found',len(found),flush=True)
    return found
def show(bits,l):
    names=['u1','u2','u3','u4','u5']
    t=['a.'+names[i] for i in range(5) if (l>>i)&1]
    t+=[names[i]+'.'+names[j] for k,(i,j) in enumerate(itertools.combinations(range(5),2)) if (bits>>k)&1]
    return ' + '.join(t)
# sanity: triangle with one quadric, l = u1
f=run([(0,1),(1,2),(0,2)],[0b00001],'triangle, 1 quadric (sanity)')
print('   e.g.',show(f[0][0],0b00001))
t0=time.time()
C5=[(0,1),(1,2),(2,3),(3,4),(4,0)]
f=run(C5,[0b00001,0b00100],'C5, 2 quadrics, l = u1, u3',limit=True)
print('   time %.0fs'%(time.time()-t0))
if f: print('   A1 =',show(f[0][0],0b00001)); print('   A2 =',show(f[0][1],0b00100))
