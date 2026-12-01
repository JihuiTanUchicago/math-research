# r442.py (round 437): family of six-row pairs: product 2: P'=y0w0, P=y0(w_c+w_d); product 1: P'=z0w_f, P=y_g w_f + z0 w_h.
# Random sampling over (c,d,f,g,h) for one prime (or exhaustive if small); report max rows and parameter sets with 6 rows.
import sys,random,time,itertools
p,lam,TL=int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]); ST=int(sys.argv[4]) if len(sys.argv)>4 else 0; CN=int(sys.argv[5]) if len(sys.argv)>5 else 10**9; sys.argv=sys.argv[:3]
src=open('r399.py').read().split("hist={}; best=(0,None); t0=time.time()")[0]
exec(src)
Y=lambda i:i%p; Z=lambda i:p+i%p; W=lambda i:2*p+i%p
srt=lambda a,b: tuple(sorted((a,b)))
gen_cache={}
def gens(Q):
    k=tuple(Q)
    if k not in gen_cache: gen_cache[k]=gens_P(k)
    return gen_cache[k]
def rows(prods):
    gs=[]
    for Pp,P in prods: gs+=gens(Pp)+gens(P)
    B=basis_of(gs); return [a for a in range(p) if red(B,Trow[a])==0]
t0=time.time(); hist={}; six=[]
space=[(c,d,f,g,h) for c in range(1,p) for d in range(c+1,p) for f in range(p) for g in range(p) for h in range(p) if h!=f]
space=space[ST:ST+CN]; exh=True
it=iter(space) if exh else None
cnt=0
while time.time()-t0<TL:
    if exh:
        try: c,d,f,g,h=next(it)
        except StopIteration: break
    else:
        c,d,f,g,h=random.choice(space)
    pr=[((srt(Z(0),W(f)),),(srt(Y(g),W(f)),srt(Z(0),W(h)))),((srt(Y(0),W(0)),),(srt(Y(0),W(c)),srt(Y(0),W(d))))]
    r=rows(pr); cnt+=1; hist[len(r)]=hist.get(len(r),0)+1
    if len(r)>=6 and len(six)<50: six.append((c,d,f,g,h,r))
print('p',p,'lambda',lam,'exhaustive' if exh else 'sampled',cnt,'of',len(space),'| rows histogram',dict(sorted(hist.items())),'| six-row params (c,d,f,g,h,rows):',six,flush=True)
