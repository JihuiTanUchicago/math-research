import sys,json,time,os,collections,subprocess,random
MYARGV=list(sys.argv)
exec(open('r251.py').read().split("k3=collections.Counter()")[0])
exec("def conv"+open('r246.py').read().split("def conv")[1].split("def solve_aff")[0])
v=lambda *a: sum(1<<i for i in a)
R3=[[v(0),v(7),v(9)],[v(0,5),v(7),v(9)],[v(0,5,6),v(7),v(9)],[v(5),v(6),v(8)],[v(5),v(6,7),v(8)]]
k1=json.load(open('r279_keys1.json')); k2=json.load(open('r279_keys2.json')); S=json.load(open('r273_side4.json'))
c1={}; c2={}
def side1(a):
    if a not in c1: ri,x=k1[a]; c1[a]=conv(T0,n,list(R3[ri])+[x])
    return c1[a]
def side2(b):
    if b not in c2: i,y=k2[b]; c2[b]=conv(T0,n,list(S[i]['k'])+[y])
    return c2[b]
def glued(a,b):
    """returns list of monomials as (Kmask 8 bits, free mask 12 bits)"""
    M=collections.Counter()
    for t in side1(a):
        K=t&7; fr=((t>>3)&1)|(((t>>4)&63)<<1); M[(K,fr)]^=1
    for t in side2(b):
        K=(t&15)<<3; fr=((t>>5)&31)<<7
        if t>>4&1:
            M[(K,fr|1)]^=1; M[(K|128,fr)]^=1
        else: M[(K,fr)]^=1
    return [m for m,c in M.items() if c]
def line(a,b):
    M=glued(a,b); C=[[] for _ in range(8)]; T2=[]
    for K,fr in M:
        c=bin(K).count('1'); assert c>=1
        if c==1: C[K.bit_length()-1].append(fr)
        elif c==2:
            ks=[k for k in range(8) if K>>k&1]; assert bin(fr).count('1')==1; T2+=[ks[0],ks[1],fr.bit_length()-1]
    assert not C[7]
    return ' '.join('%d '%len(c)+' '.join(map(str,c)) for c in C)+' %d '%(len(T2)//3)+' '.join(map(str,T2))
def forms(a,b):
    ri,x=k1[a]; i,y=k2[b]; return list(R3[ri])+[z<<10 for z in S[i]['k']]+[x|(y<<10)]
def so8(lines,allc=False):
    env=dict(os.environ); 
    if allc: env['SO8ALL']='1'
    o=subprocess.run(['sat/so8'],input='\n'.join(lines)+'\n',capture_output=True,text=True,env=env).stdout.split('\n')
    return [list(map(int,l.split())) for l in o if l.strip()]
hits=[]
for fn in ('r279_h0.txt','r279_h1.txt'):
    for l in open(fn):
        if l.startswith('HIT'): _,a,b,nn=l.split(); hits.append((int(a),int(b),int(nn)))
if __name__=='__main__':
    mode=MYARGV[1]; t0=time.time()
    if mode=='validate':
        exec(open('r274.py').read().split("\nif __name__=='__main__'")[0].split("def so8")[0])
        T20=set(T0)|{t<<10 for t in T0}; random.seed(280); same=0; smp=random.sample(hits,4)
        for a,b,nn in smp:
            g=forms(a,b); NB=complete(g,20); inv=invert(NB,20); img=[{1<<q for q in range(20) if inv[w]>>q&1} for w in range(20)]; T=set()
            for mono in T20:
                P={0}
                for w in range(20):
                    if mono>>w&1: P=pm(P,img[w])
                T^=P
            Pg=P8([{t&~255 for t in T if t&255==1<<k} for k in range(8)],[t for t in T if bin(t&255).count('1')==2])
            A=so8([soline(Pg)])[0]; B=so8([line(a,b)])[0]; same+=(A[:5]==B[:5]); print('  generic',A[:5],'glued',B[:5],flush=True)
        print('validation: identical on',same,'of 4 | t=%.0f'%(time.time()-t0))
        t1=time.time(); smp=random.sample(hits,60); out=so8([line(a,b) for a,b,nn in smp]); dt=time.time()-t1
        print('timing: %.3f s per killer on 60 random hits | classes tested %d | passes %d | flags %d'%(dt/60,sum(o[3] for o in out if o[2]>=0),sum(o[4] for o in out if o[2]>=0),sum(1 for o in out if o[2]<0)))
        print('by nn: ',sorted(collections.Counter((nn,o[2]) for (a,b,nn),o in zip(smp,out)).items()))
