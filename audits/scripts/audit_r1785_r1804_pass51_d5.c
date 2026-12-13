/* Audit run 210 (audit pass 51; status rounds 1785 to 1804; MILESTONE_B Sections 666 to 672, R838 to R844).
   Independent of the author programs and of their hill-climbing samples: RANDOM normal forms at d = 5 with a
   density parameter (each off-diagonal coefficient bit is 1 with probability pc/100), t = 3.
   Normal form: B symmetric bilinear on F2^5, B(e_i,e_i) = e_i; M_x y = B(x,y); R_3 = {x : rank M_x <= 3};
   N[x][y] = [B(x,y) = x] on R_3; modification (x,c), c != 0 in im M_x: row x replaced by [B(x,y) = x + c].
   Checks per form:
     corank 1: v, rho, P = supp v, S = supp rho, s = sum S; X1 of run 155 (pushforward odd somewhere iff
       second-moment matrix nonzero) on every fibre; single repairs by direct rank against the prediction of
       R838 (x in P and odd shift); if no single repair (F396 type): pairs of modifications at distinct fibres
       by direct rank (C1547: corank + 1 suffice), split in/in, mixed, out/out; s = 0 => P inside S (670.3 item 2).
     corank 2: pairs by direct rank; if none, triples (C1547).
     corank 3: triples by direct rank; if none, 4-tuples are NOT searched (reported as 'needs more').
   Usage: prog seed forms pc.   gcc -O2 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#define D 5
#define NN 32
static uint64_t st; static uint32_t rnd(void){ st^=st<<13; st^=st>>7; st^=st<<17; return (uint32_t)(st>>16); }
static int rk(const uint32_t *v,int m){ uint32_t p[32]; memset(p,0,sizeof p); int r=0; for(int i=0;i<m;i++){ uint32_t x=v[i]; while(x){ int c=__builtin_ctz(x); if(!p[c]){p[c]=x;r++;break;} x^=p[c]; } } return r; }
static uint32_t ker1(const uint32_t *rows,int m){ uint32_t a[32]; memcpy(a,rows,m*sizeof(uint32_t)); int piv[32]; for(int c=0;c<m;c++) piv[c]=-1; int r=0;
  for(int c=0;c<m;c++){ int q=-1; for(int i=r;i<m;i++) if(a[i]>>c&1){q=i;break;} if(q<0) continue; uint32_t t=a[q];a[q]=a[r];a[r]=t; for(int i=0;i<m;i++) if(i!=r&&(a[i]>>c&1)) a[i]^=a[r]; piv[c]=r++; }
  for(int c=0;c<m;c++) if(piv[c]<0){ uint32_t z=1u<<c; for(int c2=0;c2<m;c2++) if(piv[c2]>=0&&(a[piv[c2]]>>c&1)) z|=1u<<c2; return z; } return 0; }
int main(int argc,char**argv){ st=strtoull(argv[1],0,10)*0x9E3779B97F4A7C15ULL+12345; long F=atol(argv[2]); int pc=atoi(argv[3]);
  long cor[8]={0}, msum=0, x1bad=0, fib=0, predbad=0, c1single=0, c1nosingle=0, c1pair=0, c1nopair=0, pin=0,pmix=0,pout=0,
       s0=0, s0inS=0, zeroInP=0, c2pair=0, c2nopair=0, c2triple=0, c2notriple=0, c3triple=0, c3more=0, big=0, printed=0, printed2=0;
  for(long f=0;f<F;f++){ uint32_t bee[D][D]; for(int i=0;i<D;i++){ bee[i][i]=1u<<i; for(int j=i+1;j<D;j++){ uint32_t w=0; for(int k=0;k<D;k++) if((int)(rnd()%100)<pc) w|=1u<<k; bee[i][j]=bee[j][i]=w; } }
    static uint32_t B[NN][NN]; int pts[NN], m=0, isR[NN];
    for(int x=0;x<NN;x++){ uint32_t v[D]; for(int j=0;j<D;j++){ uint32_t s=0; for(int i=0;i<D;i++) if(x>>i&1) s^=bee[i][j]; v[j]=s; }
      isR[x]=rk(v,D)<=3; for(int y=0;y<NN;y++){ uint32_t s=0; for(int j=0;j<D;j++) if(y>>j&1) s^=v[j]; B[x][y]=s; } }
    for(int x=0;x<NN;x++) if(isR[x]) pts[m++]=x;
    uint32_t rows[NN], cols[NN]; memset(cols,0,sizeof cols);
    for(int i=0;i<m;i++){ uint32_t r=0; for(int j=0;j<m;j++) if(B[pts[i]][pts[j]]==(uint32_t)pts[i]){ r|=1u<<j; cols[j]|=1u<<i; } rows[i]=r; }
    int k=m-rk(rows,m); cor[k>7?7:k]++; msum+=m; if(k==0) continue;
    /* modification list */
    static int mi[NN*31]; static uint32_t mr[NN*31]; int nm=0;
    for(int i=0;i<m;i++){ int x=pts[i]; for(int t=0;t<NN;t++){ if(t==x) continue; int inim=0; for(int y=0;y<NN;y++) if(B[x][y]==(uint32_t)t){inim=1;break;} if(!inim) continue;
        uint32_t r=0; for(int j=0;j<m;j++) if(B[x][pts[j]]==(uint32_t)t) r|=1u<<j; mi[nm]=i; mr[nm]=r; nm++; } }
    uint32_t w[NN];
    if(k==1){ uint32_t rho=ker1(rows,m), v=ker1(cols,m); int s=0; for(int j=0;j<m;j++) if(rho>>j&1) s^=pts[j];
      if(pts[0]==0&&(v&1)) zeroInP++;
      if(!s){ s0++; if((v&~rho)==0) s0inS++; else if(printed2<2){ printed2++; printf("  s = 0 form with supp v NOT inside S (seed %s, index %ld): m=%d, |P|=%d, |S|=%d; coefficients",argv[1],f,m,__builtin_popcount(v),__builtin_popcount(rho)); for(int i=0;i<D;i++) for(int j=i+1;j<D;j++) printf(" %u",bee[i][j]); printf("\n"); } }
      for(int i=0;i<m;i++){ int x=pts[i], cnt[NN]={0}; uint32_t A[D]={0};
        for(int j=0;j<m;j++) if(rho>>j&1){ uint32_t u=B[x][pts[j]]; cnt[u]++; for(int q=0;q<D;q++) if(u>>q&1) A[q]^=u; }
        int odd=0,quad=0; for(int u=0;u<NN;u++) if(cnt[u]&1) odd=1; for(int q=0;q<D;q++) if(A[q]) quad=1; fib++; if(odd!=quad) x1bad++; }
      int single=0;
      for(int a=0;a<nm;a++){ memcpy(w,rows,sizeof w); w[mi[a]]=mr[a]; int rep=rk(w,m)==m; int pred=(v>>mi[a]&1)&&(__builtin_popcount((mr[a]^rows[mi[a]])&rho)&1); if(rep!=pred) predbad++; single|=rep; }
      if(single) c1single++; else { c1nosingle++; long np=0;
        for(int a=0;a<nm;a++) for(int b=a+1;b<nm;b++){ if(mi[a]==mi[b]) continue; memcpy(w,rows,sizeof w); w[mi[a]]=mr[a]; w[mi[b]]=mr[b];
          if(rk(w,m)==m){ np++; int ia=v>>mi[a]&1, ib=v>>mi[b]&1; if(ia&&ib) pin++; else if(ia||ib) pmix++; else pout++; } }
        if(np) c1pair++; else c1nopair++;
        if(printed<6){ printed++; printf("  no-single-repair form (seed %s, index %ld): m=%d, |P|=%d, |S|=%d, s=%d, repairing pairs %ld; coefficients",argv[1],f,m,__builtin_popcount(v),__builtin_popcount(rho),s,np);
          for(int i=0;i<D;i++) for(int j=i+1;j<D;j++) printf(" %u",bee[i][j]); printf("\n"); } } }
    else if(k==2||k==3){ if(m>24){ big++; continue; }
      int found=0;
      if(k==2){ for(int a=0;a<nm&&!found;a++) for(int b=a+1;b<nm&&!found;b++){ if(mi[a]==mi[b]) continue; memcpy(w,rows,sizeof w); w[mi[a]]=mr[a]; w[mi[b]]=mr[b]; if(rk(w,m)==m) found=1; }
        if(found){ c2pair++; continue; } c2nopair++; }
      for(int a=0;a<nm&&!found;a++) for(int b=a+1;b<nm&&!found;b++){ if(mi[a]==mi[b]) continue; for(int c=b+1;c<nm&&!found;c++){ if(mi[c]==mi[a]||mi[c]==mi[b]) continue;
          memcpy(w,rows,sizeof w); w[mi[a]]=mr[a]; w[mi[b]]=mr[b]; w[mi[c]]=mr[c]; if(rk(w,m)==m) found=1; } }
      if(k==2){ if(found) c2triple++; else c2notriple++; } else { if(found) c3triple++; else c3more++; } } }
  printf("seed %s, %ld forms, density %d%%: mean |R_3| %.2f; corank histogram 0:%ld 1:%ld 2:%ld 3:%ld 4:%ld 5:%ld 6:%ld 7+:%ld\n",argv[1],F,pc,(double)msum/F,cor[0],cor[1],cor[2],cor[3],cor[4],cor[5],cor[6],cor[7]);
  printf(" corank 1: single repair exists %ld; none %ld (of these: pair repair exists %ld, NO pair repair %ld; repairing pairs in/in %ld, mixed %ld, out/out %ld)\n",c1single,c1nosingle,c1pair,c1nopair,pin,pmix,pout);
  printf(" corank 1: R838 (k = 1) prediction mismatches %ld; X1 violations %ld of %ld fibres; s = 0 in %ld forms, supp v inside S in %ld; 0 in supp v: %ld\n",predbad,x1bad,fib,s0,s0inS,zeroInP);
  printf(" corank 2: pair repair %ld; no pair %ld (triple repair %ld, NO triple %ld). corank 3: triple repair %ld; needs more than 3 (4-tuples not searched) %ld; skipped (|R_3| > 24) %ld\n",c2pair,c2nopair,c2triple,c2notriple,c3triple,c3more,big);
  return 0; }
