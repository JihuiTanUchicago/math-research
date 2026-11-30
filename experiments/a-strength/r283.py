import sys,json,time,os,collections,subprocess,random,itertools
MYARGV=list(sys.argv)
exec(open('r251.py').read().split("k3=collections.Counter()")[0])
exec("def conv"+open('r246.py').read().split("def conv")[1].split("def solve_aff")[0])
v=lambda *a: sum(1<<i for i in a)
R3=[[v(0),v(7),v(9)],[v(0,5),v(7),v(9)],[v(0,5,6),v(7),v(9)],[v(5),v(6),v(8)],[v(5),v(6,7),v(8)]]
k1=json.load(open('r282_keys1.json')); k2=json.load(open('r282_keys2.json'))
cc={}
def sidec(ri,a,b):
    if (ri,a,b) not in cc: cc[(ri,a,b)]=conv(T0,n,list(R3[ri])+[a,b])
    return cc[(ri,a,b)]
def glued(a,b):
    M=collections.Counter(); ri,x1,x2=k1[a]; rj,y1,y2=k2[b]
    for t in sidec(ri,x1,x2):
        M[(t&7,((t>>3)&3)|(((t>>5)&31)<<2))]^=1
    for t in sidec(rj,y1,y2):
        K=(t&7)<<3; fr=((t>>5)&31)<<7; opts=[(K,fr)]
        for i in (0,1):
            if t>>(3+i)&1:
                new=[]
                for (K_,f_) in opts:
                    new.append((K_,f_|(1<<i)))
                    if not K_>>(6+i)&1: new.append((K_|(1<<(6+i)),f_))
                opts=new
        for o in opts: M[o]^=1
    return [m for m,c in M.items() if c]
def line(a,b):
    C=[[] for _ in range(8)]; T2=[]
    for K,fr in glued(a,b):
        c=bin(K).count('1'); assert c>=1
        if c==1: C[K.bit_length()-1].append(fr)
        elif c==2:
            ks=[k for k in range(8) if K>>k&1]; assert bin(fr).count('1')==1; T2+=[ks[0],ks[1],fr.bit_length()-1]
    assert not C[6] and not C[7]
    return ' '.join('%d '%len(c)+' '.join(map(str,c)) for c in C)+' %d '%(len(T2)//3)+' '.join(map(str,T2))
def forms(a,b):
    ri,x1,x2=k1[a]; rj,y1,y2=k2[b]; return list(R3[ri])+[z<<10 for z in R3[rj]]+[x1|(y1<<10),x2|(y2<<10)]
def so8(lines,allc=False):
    env=dict(os.environ)
    if allc: env['SO8ALL']='1'
    o=subprocess.run(['sat/so8'],input='\n'.join(lines)+'\n',capture_output=True,text=True,env=env).stdout.split('\n')
    return [list(map(int,l.split())) for l in o if l.strip()]
hits=[]
for fn in ('r282_h0.txt','r282_h1.txt'):
    for l in open(fn):
        if l.startswith('HIT '): _,a,b,nn=l.split(); hits.append((int(a),int(b)))
if __name__=='__main__':
    t0=time.time()
    exec(open('r274.py').read().split("\nif __name__=='__main__'")[0].split("def so8")[0])
    T20=set(T0)|{t<<10 for t in T0}; random.seed(283); same=0
    for a,b in random.sample(hits,3):
        g=forms(a,b); NB=complete(g,20); inv=invert(NB,20); img=[{1<<q for q in range(20) if inv[w]>>q&1} for w in range(20)]; T=set()
        for mono in T20:
            P={0}
            for w in range(20):
                if mono>>w&1: P=pm(P,img[w])
            T^=P
        Pg=P8([{t&~255 for t in T if t&255==1<<k} for k in range(8)],[t for t in T if bin(t&255).count('1')==2])
        A=so8([soline(Pg)])[0]; B=so8([line(a,b)])[0]; same+=(A[:5]==B[:5]); print('  generic',A[:5],'glued',B[:5],flush=True)
    print('validation: identical on',same,'of 3 | t=%.0f'%(time.time()-t0),flush=True)
    out=so8([line(a,b) for a,b in hits],True)
    print('second order on',len(out),'survivors: rank-8 classes',sum(o[3] for o in out),'| passes',sum(o[4] for o in out),'in',sum(1 for o in out if o[4]),'killers | flags',sum(1 for o in out if o[2]<0),'| t=%.0f'%(time.time()-t0))
    L=[[a,b,c] for (a,b),o in zip(hits,out) for c in o[6:]]
    json.dump(L,open('r283_list.json','w')); print('passing arrangements listed:',len(L))
