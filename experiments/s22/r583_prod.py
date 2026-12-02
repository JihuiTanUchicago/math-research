exec(open('r582_sq.py').read().split('rng=random.Random(5)')[0])
def prod(T,U): return [tuple((a[i],b[i]) for i in range(3)) for a in T for b in U]
gs=[]
for k in [3,4,6]:
    vs=list(range(k+1)); gs.append((f"P{k}",[[v for v in vs if v%3==i] for i in range(3)],[(i,i+1) for i in range(k)]))
gs.append(("C3",[[0],[1],[2]],[(0,1),(1,2),(0,2)]))
for n_per in [2,3]:
    for s in range(2): p,E=graph(n_per,3,91*n_per+s); gs.append((f"r{n_per}.{s}",p,E))
info=[(nm,support(p,E),vc(sum(len(x) for x in p),E),nu(E),len(E)) for nm,p,E in gs]
print("G H  VC(G) nu(H) VC(H) |E_H|  SR(TG x TH)  VC*nu  VC*VC  VC*|E|")
viol=0
for (a,TA,va,na,ea),(b,TB,vb,nb,eb) in itertools.combinations_with_replacement(info,2):
    s,st=sc(prod(TA,TB),60); lo=max(va*nb,vb*na)
    viol+= s<lo
    print(a,b,va,nb,vb,eb,s,("" if st==0 else "?"),lo,va*vb,min(va*eb,vb*ea),flush=True)
print("violations of SR >= max(VC(G)nu(H), VC(H)nu(G)):",viol)
