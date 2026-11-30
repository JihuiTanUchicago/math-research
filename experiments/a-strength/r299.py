import sys,itertools,collections,time
MYSRC=open('r254.py').read()
exec(MYSRC.split("\nif __name__=='__main__'")[0])
pre=MYSRC.split("\nif __name__=='__main__':")[1].split("    t0=time.time()")[0]
exec("\n".join(l[4:] for l in pre.split("\n")),globals())
par=lambda x:bin(x).count('1')&1
t0=time.time(); tot=0
for i in range(len(reps)):
    for j in range(i,len(reps)):
        C=CR[i]+[{q<<10 for q in c} for c in CR[j]]
        def lin(code):
            s=set()
            for k in range(6):
                if code>>k&1: s^=C[k]
            return s
        subs=set(); hits=[]; tested=0
        for u1 in range(1,64):
            for u2 in range(u1+1,64):
                key=frozenset((u1,u2,u1^u2))
                if key in subs: continue
                subs.add(key)
                Uel=[x for x in range(1,64) if not par(x&u1) and not par(x&u2)]
                ub=[]
                for x in Uel:
                    if rk(ub+[x])>len(ub): ub.append(x)
                cb=[]; cur=list(ub)
                for k in range(6):
                    if rk(cur+[1<<k])>len(cur): cur.append(1<<k); cb.append(1<<k)
                assert len(ub)==4 and len(cb)==2
                monos={}; enc=lambda s: sum(1<<monos.setdefault(q,len(monos)) for q in s)
                basis={}
                for x in ub:
                    Ux=lin(x)
                    for q in quads:
                        v=enc(pm(Ux,{q}))
                        while v:
                            h=v.bit_length()-1
                            if h in basis: v^=basis[h]
                            else: basis[h]=v; break
                v=enc(pm(lin(cb[0]),lin(cb[1]))); tested+=1
                while v:
                    h=v.bit_length()-1
                    if h in basis: v^=basis[h]
                    else: break
                if v==0: hits.append((ub,cb))
        tot+=len(hits)
        # side type of hits: dim of U cap side1 (bits 0-2) and side2
        typ=collections.Counter((sum(1 for x in span(ub) if x and x<8).bit_length(),sum(1 for x in span(ub) if x and x&7==0).bit_length()) for ub,cb in hits)
        print('pair reps',i,j,': U tested',tested,'| hits',len(hits),'| (dim U cap side1, dim U cap side2):',sorted(typ.items()),'t=%.0f'%(time.time()-t0),flush=True)
print('total hits',tot)
