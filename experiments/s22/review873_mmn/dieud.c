#include <stdio.h>
#include <string.h>
static int ent(int m,int r,int c){return (m>>(3*r+c))&1;}
static int det(int m){int d=0;
 d^= ent(m,0,0)&ent(m,1,1)&ent(m,2,2); d^= ent(m,0,1)&ent(m,1,2)&ent(m,2,0); d^= ent(m,0,2)&ent(m,1,0)&ent(m,2,1);
 d^= ent(m,0,2)&ent(m,1,1)&ent(m,2,0); d^= ent(m,0,0)&ent(m,1,2)&ent(m,2,1); d^= ent(m,0,1)&ent(m,1,0)&ent(m,2,2); return d;}
static int matvec(int m,int u){int r,c,o=0;for(r=0;r<3;r++){int s=0;for(c=0;c<3;c++)s^=ent(m,r,c)&((u>>c)&1);o|=s<<r;}return o;}
static int vecmat(int w,int m){int r,c,o=0;for(c=0;c<3;c++){int s=0;for(r=0;r<3;r++)s^=ent(m,r,c)&((w>>r)&1);o|=s<<c;}return o;}
int sing[512],par[512];
int main(){int m,a,b,c;
 for(m=0;m<512;m++){sing[m]=!det(m);par[m]=__builtin_popcount(m)&1;}
 long nsub=0,nsing6=0,nker=0,nimg=0,nboth=0,nother=0,nsing7=0,nsub7=0;
 /* dim 7: dual 2-dim U=<a,b>, a<b canonical: a smallest nonzero, b next smallest (span = {a,b,a^b}) */
 for(a=1;a<512;a++)for(b=a+1;b<512;b++){ if((a^b)<b) continue; nsub7++;
   int ok=1; for(m=0;m<512&&ok;m++) if(!par[m&a]&&!par[m&b]&&!sing[m]) ok=0; if(ok)nsing7++; }
 for(a=1;a<512;a++)for(b=a+1;b<512;b++){ if((a^b)<b) continue;
  for(c=b+1;c<512;c++){ if(c==(a^b)) continue;
    /* c must be smallest element outside span{a,b}; span{a,b,c} elements: c,c^a,c^b,c^a^b all >= c */
    if((c^a)<c||(c^b)<c||(c^a^b)<c) continue;
    nsub++;
    int ok=1,W[64],nw=0;
    for(m=0;m<512;m++) if(!par[m&a]&&!par[m&b]&&!par[m&c]){ W[nw++]=m; if(!sing[m]){ok=0;break;} }
    if(!ok) continue; nsing6++;
    int k=0,im=0,u;
    for(u=1;u<8;u++){int i,z=1;for(i=0;i<nw;i++)if(matvec(W[i],u)){z=0;break;} if(z)k=1;}
    for(u=1;u<8;u++){int i,z=1;for(i=0;i<nw;i++)if(vecmat(u,W[i])){z=0;break;} if(z)im=1;}
    if(k&&im)nboth++; else if(k)nker++; else if(im)nimg++; else nother++;
  }}
 printf("7-dim subspaces enumerated %ld, singular ones %ld\n",nsub7,nsing7);
 printf("6-dim subspaces enumerated %ld (expected Gaussian binom [9,3]_2=788035)\n",nsub);
 printf("singular 6-dim: %ld ; common kernel only %ld, common left kernel only %ld, both %ld, neither %ld\n",nsing6,nker,nimg,nboth,nother);
}
