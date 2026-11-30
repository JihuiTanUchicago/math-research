import sys,json,time,os,collections,subprocess,random,itertools
MYARGV2=list(sys.argv)
exec(open('r284.py').read().split("\nif __name__=='__main__'")[0])
NB1=complete(K1+A1,n); Zs=[]
for c in range(1,32):
    z=0
    for i in range(5):
        if c>>i&1: z^=NB1[5+i]
    Zs.append(z)
SIDE={z:conv(T0,n,K1+A1+[z]) for z in Zs}
for z in Zs: assert {t for t in SIDE[z] if not t&3}=={0b11100}
def line4(z,zp,M,eps):
    Minv=matinv3(list(M)); R=collections.Counter()
    for t in SIDE[z]:
        R[(t&3,((t>>2)&15)|(((t>>6)&15)<<4))]^=1
    sub=[[(0,1<<k) for k in range(3) if Minv[m]>>k&1]+[(1<<(4+k),0) for k in range(3) if Minv[m]>>k&1] for m in range(3)]
    zsub=collections.Counter([(0,8),(128,0)])
    for m in range(3):
        if eps>>m&1:
            for mm in sub[m]: zsub[mm]^=1
    zsub=[mm for mm,c in zsub.items() if c]
    for t in SIDE[zp]:
        P=[((t&3)<<2,((t>>6)&15)<<8)]
        for m in range(3):
            if t>>(2+m)&1: P=pmul(P,sub[m])
        if t>>5&1: P=pmul(P,zsub)
        for mm in P: R[mm]^=1
    C=[[] for _ in range(8)]; T2=[]
    for (K,fr),c in R.items():
        if not c: continue
        kc=bin(K).count('1'); assert kc>=1
        if kc==1: C[K.bit_length()-1].append(fr)
        elif kc==2:
            ks=[k for k in range(8) if K>>k&1]; assert bin(fr).count('1')==1; T2+=[ks[0],ks[1],fr.bit_length()-1]
    return ' '.join('%d '%len(c)+' '.join(map(str,c)) for c in C)+' %d '%(len(T2)//3)+' '.join(map(str,T2))
def forms4(z,zp,M,eps):
    g=forms(K1,A1,M); e=0
    for m in range(3):
        if eps>>m&1: e^=A1[m]
    return g[:4]+g[4:]+[z|((zp^e)<<10)]
if __name__=='__main__':
    t0=time.time()
    if MYARGV2[1]=='validate':
        exec(open('r274.py').read().split("\nif __name__=='__main__'")[0].split("def so8")[0])
        T20=set(T0)|{t<<10 for t in T0}; random.seed(2842); same=0
        for _ in range(3):
            z=random.choice(Zs); zp=random.choice(Zs); M=random.choice(GL3); eps=random.randrange(8); g=forms4(z,zp,M,eps)
            NB=complete(g,20); inv=invert(NB,20); img=[{1<<q for q in range(20) if inv[w]>>q&1} for w in range(20)]; T=set()
            for mono in T20:
                P={0}
                for w in range(20):
                    if mono>>w&1: P=pm(P,img[w])
                T^=P
            assert all(t&255 for t in T), 'not a killer'
            Pg=P8([{t&~255 for t in T if t&255==1<<k} for k in range(8)],[t for t in T if bin(t&255).count('1')==2])
            A=so8([soline(Pg)])[0]; B=so8([line4(z,zp,M,eps)])[0]; same+=(A[:5]==B[:5]); print('  generic',A[:5],'substitution',B[:5],flush=True)
        print('validation: identical on',same,'of 3 | t=%.0f'%(time.time()-t0))
    else:
        shard=int(MYARGV2[2]); budget=float(MYARGV2[3]); fn='r284b_progress_%d.json'%shard
        st=json.load(open(fn)) if os.path.exists(fn) else {'next':0,'killers':0,'rank8k':0,'rank8':0,'pass':0,'flags':0,'passing':[],'kdim':{}}
        jobs=[(z,zp) for z in Zs for zp in Zs][shard::2]
        while st['next']<len(jobs) and time.time()-t0<budget:
            z,zp=jobs[st['next']]; keys=[(M,eps) for M in GL3 for eps in range(8)]
            out=so8([line4(z,zp,M,eps) for M,eps in keys])
            for (M,eps),o in zip(keys,out):
                st['killers']+=1; st['kdim'][str(o[0])]=st['kdim'].get(str(o[0]),0)+1
                if o[2]<0: st['flags']+=1; continue
                if o[3]: st['rank8k']+=1; st['rank8']+=o[3]
                if o[4]: st['pass']+=o[4]; st['passing'].append([z,zp,list(M),eps,o[4]])
            st['next']+=1; json.dump(st,open(fn,'w'))
        print('shard',shard,'(z,z\') done',st['next'],'of',len(jobs),'| killers',st['killers'],'| with rank-8',st['rank8k'],'| classes',st['rank8'],'| passes',st['pass'],'| flags',st['flags'],'| kernel dims',sorted(st['kdim'].items(),key=lambda q:int(q[0])),'| t=%.0f'%(time.time()-t0))
