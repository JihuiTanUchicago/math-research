import sys
MYARGV2=list(sys.argv)
exec(open('r297.py').read().split("\nif __name__=='__main__'")[0])
exec(open('r240.py').read().split("\nif __name__=='__main__'")[0])
t0=time.time()
def rot(f,r1,r2):
    g=0
    for i in range(5):
        if f>>(5+i)&1: g|=1<<(5+(i+r1)%5)
        if f>>(15+i)&1: g|=1<<(15+(i+r2)%5)
    return g
insts=[(20,SL,sorted(build(forms(l)))) for l in range(256)]
res=batchN(insts,'r297b',60,8); print('all 256 lifts:',dict(collections.Counter(res)),'t=%.0f'%(time.time()-t0),flush=True)
rp=[(r1,r2) for r1 in range(5) for r2 in range(5)]
ins2=[]
for r1,r2 in rp:
    F=[rot(f,r1,r2) for f in forms()]; T=build(F); assert firstorder(T)[0]; ins2.append((20,SL,sorted(T)))
res=batchN(ins2,'r297c',60,8); print('all 25 cover pairs (rotations):',dict(collections.Counter(res)),'t=%.0f'%(time.time()-t0),flush=True)
for l in [0,35,146]:
    nn,sl,T=insts[l]; print('independent check lift',l,check(nn,sl,T,'r297d',100),'t=%.0f'%(time.time()-t0),flush=True)
