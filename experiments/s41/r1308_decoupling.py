# Single-vertex decoupling bound for the triangle count (Section 168):
#   |phi(theta)|^2 <= D(theta) := E_{z, y1, y1'} prod_{u in B} |q + p exp(2 i theta a_u)|,  a_u = sum_{w in A} z_{uw} (y1_w - y1'_w),
# where the star of a vertex v is split into A (first half of the other vertices) and B (second half), y1, y1' are independent copies of the
# star pairs to A, z the pairs between A and B. Monte Carlo estimate of D(theta) and of -log D / n on a theta grid.
import numpy as np, sys
rng=np.random.default_rng(1308); p=0.5; q=1-p
thetas=np.array([1e-3,3e-3,1e-2,3e-2,0.1,0.3,1.0,np.pi/3,np.pi/2,2.0,np.pi])
for n in [30,60,120]:
    m=(n-1)//2; nb=n-1-m; S=4000
    y1=(rng.random((S,m))<p).astype(int); y2=(rng.random((S,m))<p).astype(int)
    z=(rng.random((S,nb,m))<p).astype(int)
    a=np.einsum('sbm,sm->sb',z,y1-y2)
    out=[]
    for th in thetas:
        D=np.mean(np.prod(np.abs(q+p*np.exp(2j*th*a)),axis=1))
        out.append(D)
    print(f"n={n}: "+" ".join(f"th={th:.3g}:D={D:.2e}" for th,D in zip(thetas,out)))
    print(f"      -log(D)/n: "+" ".join(f"{-np.log(max(D,1e-300))/n:.3f}" for D in out)+f"   (floor of estimator about {1/np.sqrt(S):.1e}... D is a mean of products, so values below it are still meaningful only up to sampling of rare small-a events)")
