import sys, json
exec(open('r107b.py').read().split("Q={int(x)")[0])
c=[x for x,st in json.load(open('r107_res.json')) if st=='s UNKNOWN' and len(x)==int(sys.argv[1])][0]
st,dec,dt,last=sigma_sat(set(c),9,1,float(sys.argv[2]),'u%s'%sys.argv[1]); print('size',len(c),st,'%.0fs'%dt,last,flush=True)
if st=='s UNSATISFIABLE':
    for l in range(1,512):
        R=restrict(set(c),l,9)
        if not R: continue
        s,_,_,_=sigma_sat(R,8,1,30,'u%sr'%sys.argv[1])
        if s!='s SATISFIABLE': print('  first non-product restriction l =',l,s); break
    else: print('  ALL 511 restrictions are products: MINIMAL NON-PRODUCT ON 9 VARIABLES')
    print(' Q =',' + '.join(''.join('x%d'%(i+1) for i in range(9) if (m>>i)&1) for m in sorted(c)))
