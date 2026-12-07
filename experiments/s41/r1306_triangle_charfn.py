# Monte Carlo estimate of |phi(theta)| = |E exp(i theta T)| for the triangle count T of G(n, 1/2), and for T conditioned on a fixed
# realization of the pairs touching K = {0, 1, 2, 3} (the linear perturbation of Section 165). Floor: about 1/sqrt(S).
import numpy as np, sys, time
S=int(sys.argv[1]) if len(sys.argv)>1 else 200000
rng=np.random.default_rng(1306)
thetas=np.linspace(0,np.pi,721)
def tri_batch(n,B,fixed=None):
    A=np.triu(rng.random((B,n,n))<0.5,1)
    if fixed is not None:
        A[:,:4,:]=fixed[None,:4,:]
    A=A|A.transpose(0,2,1); A=A.astype(np.float32)
    return np.rint(np.einsum('bij,bjk,bki->b',A,A,A)/6).astype(np.int64)
for n in [20,30,40]:
    for cond in [False,True]:
        fixed=None
        if cond:
            F=np.triu(rng.random((n,n))<0.5,1); fixed=F
        Ts=[]; done=0; t0=time.time()
        while done<S:
            B=min(5000,S-done); Ts.append(tri_batch(n,B,fixed)); done+=B
        T=np.concatenate(Ts); sg=T.std()
        phi=np.abs(np.exp(1j*np.outer(thetas,T-T.mean())).mean(1)) if len(T)<=20000 else None
        if phi is None:
            # chunked to limit memory
            acc=np.zeros(len(thetas),dtype=complex)
            for c in range(0,len(T),20000):
                acc+=np.exp(1j*np.outer(thetas,(T[c:c+20000]-T.mean()))).sum(1)
            phi=np.abs(acc/len(T))
        th0=3/sg; mask=thetas>=th0
        mx=phi[mask].max(); amx=thetas[mask][phi[mask].argmax()]
        pts={f"pi/{q}":phi[np.argmin(abs(thetas-np.pi/q))] for q in [1,2,3]}
        print(f"n={n} {'cond K' if cond else 'free  '} S={S} sigma={sg:.1f} floor~{1/np.sqrt(S):.1e}: max|phi| on [3/sigma,pi] = {mx:.2e} at theta={amx:.3f}; "
              + " ".join(f"{k}:{v:.1e}" for k,v in pts.items()) + f"  ({time.time()-t0:.0f}s)")
