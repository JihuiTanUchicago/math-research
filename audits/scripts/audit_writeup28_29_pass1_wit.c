/* Second AI audit, run 212: proofs/WRITEUP_LOWDEG_PLANTED_CLAUDE.md Sections 28.3 and 29.1, written from the write-up
   text alone (no author program and no earlier auditor program was read for it).
   Normal form: B symmetric bilinear on F2^d, B(e_i,e_i) = e_i; M_x y = B(x,y); R_T = {x : rank M_x <= T};
   N[x][y] = [B(x,y) = x] on R_T (witness f_x(z) = [M_x z = x]); arc x -> y iff x != y, x != 0, B(x,y) = x.
   Modified witness at x: row x replaced by [B(x,y) = w], w in im M_x, w != x.
   EXHAUSTIVE over all normal forms of dimension d (d = 3: 2^9, d = 4: 2^24), T = 2 or 3. Counted per form:
     opposite arcs; cyclic; N singular; girth; minimal number (1, 2, >2) of modified witnesses making N invertible;
     single repair at a rank-1 fibre; single repair at a rank-2 fibre on a shortest cycle with target 0, with target a
     predecessor p on a shortest cycle, with target x + p; forms without single repair that are repaired by two kernel
     indicators (targets 0, 0).
   Usage: prog d T.   gcc -O2 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned u32;
static int rk(const u32 *v,int m){ u32 p[16]; memset(p,0,sizeof p); int r=0; for(int i=0;i<m;i++){ u32 x=v[i]; while(x){ int c=__builtin_ctz(x); if(!p[c]){p[c]=x;r++;break;} x^=p[c]; } } return r; }
int main(int argc,char**argv){ int d=atoi(argv[1]), T=atoi(argv[2]); int n=1<<d, np=d*(d-1)/2; long F=1L<<(d*np);
  long opp=0,cyc=0,sing=0,sing_nocyc=0,cyc_nonsing=0,girth[17]={0},one=0,two=0,more=0,r1rep=0,z0=0,zp=0,zxp=0,kk=0,maxR=0,singfib_any=0;
  for(long code=0;code<F;code++){ u32 bee[4][4]; long c=code; for(int i=0;i<d;i++){ bee[i][i]=1u<<i; for(int j=i+1;j<d;j++){ bee[i][j]=bee[j][i]=(u32)(c&(n-1)); c>>=d; } }
    u32 B[16][16]; int pts[16], rnk[16], m=0;
    for(int x=0;x<n;x++){ u32 col[4]; for(int j=0;j<d;j++){ u32 s=0; for(int i=0;i<d;i++) if(x>>i&1) s^=bee[i][j]; col[j]=s; }
      for(int y=0;y<n;y++){ u32 s=0; for(int j=0;j<d;j++) if(y>>j&1) s^=col[j]; B[x][y]=s; }
      int r=rk(col,d); if(r<=T){ rnk[m]=r; pts[m++]=x; } }
    if(m>maxR) maxR=m;
    u32 rows[16], arc[16];
    for(int i=0;i<m;i++){ u32 r=0; for(int j=0;j<m;j++) if(B[pts[i]][pts[j]]==(u32)pts[i]) r|=1u<<j; rows[i]=r; arc[i]=pts[i]?(r&~(1u<<i)):0; }
    for(int i=0;i<m;i++) for(int j=i+1;j<m;j++) if((arc[i]>>j&1)&&(arc[j]>>i&1)) opp++;
    /* walks of exact length k */
    u32 w[16]; memcpy(w,arc,sizeof(u32)*m); int g=0; u32 oncyc=0; u32 wprev[16];
    for(int k=1;k<=m && !g;k++){ for(int i=0;i<m;i++) if(w[i]>>i&1){ g=k; oncyc|=1u<<i; }
      if(g) break; memcpy(wprev,w,sizeof(u32)*m); u32 nw[16]; for(int i=0;i<m;i++){ u32 s=0; for(int j=0;j<m;j++) if(w[i]>>j&1) s|=arc[j]; nw[i]=s; } memcpy(w,nw,sizeof(u32)*m); }
    /* wprev[i] = nodes reachable from i by walks of length g-1 (valid when g >= 2) */
    int singular=(rk(rows,m)<m);
    if(g) cyc++; if(singular) sing++; if(singular&&!g) sing_nocyc++; if(g&&!singular) cyc_nonsing++;
    if(!singular) continue; girth[g]++;
    /* single repairs */
    int f1=0,f_r1=0,f0=0,fp=0,fxp=0; u32 nr[16];
    for(int i=0;i<m;i++){ int x=pts[i]; if(!x) continue; u32 im=0; for(int y=0;y<n;y++) im|=1u<<B[x][y];
      for(int t=0;t<n;t++){ if(!(im>>t&1)||t==x) continue; u32 r=0; for(int j=0;j<m;j++) if(B[x][pts[j]]==(u32)t) r|=1u<<j;
        memcpy(nr,rows,sizeof(u32)*m); nr[i]=r; if(rk(nr,m)<m) continue; f1=1; if(rnk[i]==1) f_r1=1;
        if(g && (oncyc>>i&1) && rnk[i]==2){ if(t==0) f0=1;
          for(int q=0;q<m;q++) if((arc[q]>>i&1) && g>=2 && (wprev[i]>>q&1)){ if(t==pts[q]) fp=1; if(t==(x^pts[q])) fxp=1; } } } }
    if(f1){ one++; r1rep+=f_r1; z0+=f0; zp+=fp; zxp+=fxp; if(f0||fp) singfib_any++; continue; }
    /* two repairs */
    int f2=0,fkk=0; static u32 cand[16][16]; static int ct[16][16]; int nc[16];
    for(int i=0;i<m;i++){ nc[i]=0; int x=pts[i]; if(!x) continue; u32 im=0; for(int y=0;y<n;y++) im|=1u<<B[x][y];
      for(int t=0;t<n;t++){ if(!(im>>t&1)||t==x) continue; u32 r=0; for(int j=0;j<m;j++) if(B[x][pts[j]]==(u32)t) r|=1u<<j; cand[i][nc[i]]=r; ct[i][nc[i]++]=t; } }
    for(int i=0;i<m;i++) for(int j=i+1;j<m;j++) for(int a=0;a<nc[i];a++) for(int b=0;b<nc[j];b++){ if(f2 && !(ct[i][a]==0&&ct[j][b]==0)) continue;
        memcpy(nr,rows,sizeof(u32)*m); nr[i]=cand[i][a]; nr[j]=cand[j][b]; if(rk(nr,m)==m){ f2=1; if(ct[i][a]==0&&ct[j][b]==0) fkk=1; } }
    if(f2){ two++; kk+=fkk; } else more++; }
  printf("d=%d T=%d: %ld forms, max |R_T| %ld; opposite arc pairs %ld; cyclic %ld; N singular %ld; singular but acyclic %ld; cyclic but invertible %ld\n",d,T,F,maxR,opp,cyc,sing,sing_nocyc,cyc_nonsing);
  printf(" girth of singular forms:"); for(int k=0;k<=16;k++) if(girth[k]) printf(" %d:%ld",k,girth[k]); printf("\n");
  printf(" minimal number of modified witnesses: one %ld, two %ld, more than two %ld\n",one,two,more);
  printf(" single-repair forms: with a repair at a rank-1 fibre %ld; rank-2 fibre on a shortest cycle with target 0: %ld, target predecessor p: %ld, target x+p: %ld; target 0 or p: %ld\n",r1rep,z0,zp,zxp,singfib_any);
  printf(" two-repair forms repaired by two kernel indicators (targets 0,0): %ld\n",kk);
  return 0; }
