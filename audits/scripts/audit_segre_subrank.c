/* Auditor script (run 34): exhaustive test that <3> is not a restriction of
   (t=0) the polarized Segre tensor S((a,b),(d,c)) = a c^T + d b^T and
   (t=1) the 2x2 matrix multiplication tensor M(x,y) = x0 y0^T + x1 y1^T
   over F_p, p = 2 (two independent methods) and p = 3 (method B).
   Method A (p=2 only): all 16^6 choices of x_1..x_3, z_1..z_3; a map beta exists
     iff rank(off-diagonal values + diagonal values) = rank(off-diagonal) + 3.
   Method B: for all x_1..x_3 and every line k in M_2 = F_p^4 (candidate kernel
     of beta), L_j = { S(x_j,z) mod k : S(x_i,z) in span(k) for i != j }; a
     restriction exists iff some v_j in L_j (j=1..3) are independent in M_2/k.
   Build: gcc -O2 -o audit_segre_subrank audit_segre_subrank.c ; run: ./audit_segre_subrank */
#include <stdio.h>
#include <string.h>
static int P;
static void bil(int t,const int*x,const int*z,int*o){
  if(t==0){ /* x=(a1,a2,b1,b2), z=(d1,d2,c1,c2): out[2r+s] = a_r c_s + d_r b_s */
    for(int r=0;r<2;r++)for(int s=0;s<2;s++)o[2*r+s]=(x[r]*z[2+s]+z[r]*x[2+s])%P;
  } else {  /* x=(x0,x1), z=(y0,y1): out[2r+s] = x0_r y0_s + x1_r y1_s */
    for(int r=0;r<2;r++)for(int s=0;s<2;s++)o[2*r+s]=(x[r]*z[s]+x[2+r]*z[2+s])%P;
  }
}
static void dec(int c,int*v){for(int i=0;i<4;i++){v[i]=c%P;c/=P;}}
static int rank2(int*v,int n){ /* rank of n bitmask vectors over F_2 */
  int r=0;for(int b=0;b<4;b++){int p=-1;for(int i=r;i<n;i++)if(v[i]>>b&1){p=i;break;}
    if(p<0)continue;int t=v[p];v[p]=v[r];v[r]=t;for(int i=0;i<n;i++)if(i!=r&&(v[i]>>b&1))v[i]^=v[r];r++;}
  return r;}
static long methodA(int t){
  long found=0;int x[3][4],z[3][4];static int tab[16][16];
  for(int a=0;a<16;a++)for(int b=0;b<16;b++){int xa[4],zb[4],o[4];dec(a,xa);dec(b,zb);bil(t,xa,zb,o);tab[a][b]=o[0]|o[1]<<1|o[2]<<2|o[3]<<3;}
  (void)x;(void)z;
  for(int c=0;c<16*16*16;c++){int xi[3]={c&15,c>>4&15,c>>8&15};
    for(int d=0;d<16*16*16;d++){int zj[3]={d&15,d>>4&15,d>>8&15};
      int v[9],n=0;for(int i=0;i<3;i++)for(int j=0;j<3;j++)if(i!=j)v[n++]=tab[xi[i]][zj[j]];
      int w[9];memcpy(w,v,sizeof v);int r0=rank2(w,6);
      for(int i=0;i<3;i++)v[n++]=tab[xi[i]][zj[i]];
      if(rank2(v,9)==r0+3)found++;}}
  return found;}
static int det3(int a[3][3]){
  int d=a[0][0]*(a[1][1]*a[2][2]-a[1][2]*a[2][1])-a[0][1]*(a[1][0]*a[2][2]-a[1][2]*a[2][0])+a[0][2]*(a[1][0]*a[2][1]-a[1][1]*a[2][0]);
  d%=P;if(d<0)d+=P;return d;}
static int inv(int a){for(int b=1;b<P;b++)if(a*b%P==1)return b;return 0;}
static long methodB(int t,int want){ /* want=3: count (X,k) admitting <3>; want=2: admitting <2> using x_1,x_2 only */
  long found=0;int N=P*P*P*P;
  static int tab[81][81][4];
  for(int a=0;a<N;a++)for(int b=0;b<N;b++){int xa[4],zb[4];dec(a,xa);dec(b,zb);bil(t,xa,zb,tab[a][b]);}
  for(int kc=1;kc<N;kc++){int k[4];dec(kc,k);int piv=0;while(!k[piv])piv++;if(k[piv]!=1)continue;
    /* quotient: N -> N - N[piv] k, drop coordinate piv */
    static int q[81][81][3];
    for(int a=0;a<N;a++)for(int b=0;b<N;b++){int m=0;for(int i=0;i<4;i++){if(i==piv)continue;
        int v=(tab[a][b][i]-tab[a][b][piv]*k[i])%P;if(v<0)v+=P;q[a][b][m++]=v;}}
    int lim=N; 
    for(int a=1;a<lim;a++)for(int b=1;b<lim;b++)for(int c=(want==3?1:0);c<(want==3?lim:1);c++){
      int xi[3]={a,b,c};int L[3][81][3],nL[3]={0,0,0};int ok=1;
      for(int j=0;j<want&&ok;j++){
        for(int zc=1;zc<N;zc++){int good=1;
          for(int i=0;i<want&&good;i++)if(i!=j){int*u=q[xi[i]][zc];if(u[0]|u[1]|u[2])good=0;}
          if(!good)continue;int*u=q[xi[j]][zc];if(!(u[0]|u[1]|u[2]))continue;
          int dup=0;for(int e=0;e<nL[j];e++)if(L[j][e][0]==u[0]&&L[j][e][1]==u[1]&&L[j][e][2]==u[2]){dup=1;break;}
          if(!dup){memcpy(L[j][nL[j]],u,3*sizeof(int));nL[j]++;}}
        if(!nL[j])ok=0;}
      if(!ok)continue;int hit=0;
      if(want==3){for(int e=0;e<nL[0]&&!hit;e++)for(int f=0;f<nL[1]&&!hit;f++)for(int g=0;g<nL[2]&&!hit;g++){
          int m[3][3];memcpy(m[0],L[0][e],12);memcpy(m[1],L[1][f],12);memcpy(m[2],L[2][g],12);if(det3(m))hit=1;}}
      else {for(int e=0;e<nL[0]&&!hit;e++)for(int f=0;f<nL[1]&&!hit;f++){int*u=L[0][e],*v=L[1][f];
          if((u[0]*v[1]-u[1]*v[0])%P||(u[0]*v[2]-u[2]*v[0])%P||(u[1]*v[2]-u[2]*v[1])%P)hit=1;}}
      found+=hit;}
  }
  (void)inv;return found;}
int main(void){
  const char*nm[2]={"polarized Segre","<2,2,2>"};
  for(int t=0;t<2;t++){P=2;printf("%s p=2 method A: configurations giving <3>: %ld\n",nm[t],methodA(t));fflush(stdout);}
  for(P=2;P<=3;P++)for(int t=0;t<2;t++){
    printf("%s p=%d method B: (x1,x2;k) giving <2>: %ld ; (x1,x2,x3;k) giving <3>: %ld\n",nm[t],P,methodB(t,2),methodB(t,3));fflush(stdout);}
  return 0;}
