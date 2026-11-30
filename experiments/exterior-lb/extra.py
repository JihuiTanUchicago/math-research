from pilot import *

def find_upper(n,Q,t,tries=1000):
    e=Exterior(n);q=e.enc(Q);r=Random(11881+n*37+t)
    for i in range(tries):
        aa=[r.getrandbits(e.m) for j in range(t)]
        cols=[]
        for a in aa:cols+=e.wedge_cols(a)
        sol=solve(columns_to_basis(cols)[0],q)
        if sol is not None:
            bb=[(sol>>(j*e.m))&((1<<e.m)-1) for j in range(t)]
            cert=list(zip(aa,bb));acc=set()
            for a,b in cert:acc^=mul(e.decode2(a),e.decode2(b))
            assert acc==Q
            return cert,i+1
    return None,tries

def xor_upper(labels):
    if len(labels)<4:return []
    bit=max(labels).bit_length()-1
    lo=[v for v in labels if not (v>>bit)&1];hi=[v for v in labels if (v>>bit)&1]
    if not lo or not hi:
        # choose a bit that splits the set (max label may be in all labels)
        for bit in range(bit-1,-1,-1):
            lo=[v for v in labels if not (v>>bit)&1];hi=[v for v in labels if (v>>bit)&1]
            if lo and hi:break
    out=xor_upper(lo)+xor_upper(hi)
    maps=[]
    for side in (lo,hi):
        d={}
        for a,b in combinations(side,2):d.setdefault(a^b,set()).add((1<<a)|(1<<b))
        maps.append(d)
    out += [(maps[0][d],maps[1][d]) for d in sorted(maps[0].keys()&maps[1].keys())]
    return out

if __name__=='__main__':
    for n in range(4,33):
        out=xor_upper(list(range(n)));acc=set()
        for a,b in out:acc^=mul(a,b)
        assert acc==xor_planes(n)
        if n<=10 or n in (16,32):print('xor recursive upper',n,len(out))
    for f in (xor_planes,cyclic_ap):
        for n in (8,9,10):
            Q=f(n);print(f.__name__,n,flush=True)
            for t in range(3,7):
                cert,tries=find_upper(n,Q,t,300)
                print('  upper search',t,'FOUND' if cert else 'NOT FOUND','tries',tries,'certificate',cert,flush=True)
                if cert:break
