/* Second AI audit, item 24c-5 (part 1): independent checks for
 * proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_05.md (LB19, LB20, LB21) and
 * _C_06.md (LB22, LB23).  Written without reading the repository scripts
 * phase_c5_*.py, phase_c6_*.py or pilot.py.
 * Build: gcc -O2 -o /tmp/a56 audit_lb_phase_c_05_06.c ; run: /tmp/a56
 * Exterior algebra over F_2 = squarefree commutative algebra on 12
 * variables x0 x1 x2 y0 y1 y2 z0 z1 z2 w0 w1 w2 (bits 0..11).
 * Elements: parity arrays indexed by the 12-bit variable mask. */
#include <stdio.h>
#include <string.h>
#include <stdint.h>
typedef uint64_t u64; typedef unsigned __int128 u128;
typedef struct { uint8_t c[4096]; } el;
typedef struct { u64 w[15]; } vec;
static int idx[4096], cntdeg[13], pairmask[66];
static el F[8], Q, UE[256];           /* UE[a] = element of U with coordinates a */
static void zero(el*a){memset(a,0,sizeof *a);}
static void addto(el*a,const el*b){for(int i=0;i<4096;i++)a->c[i]^=b->c[i];}
static void mul(const el*a,const el*b,el*o){
  static int la[4096],lb[4096]; int na=0,nb=0; el r; zero(&r);
  for(int i=0;i<4096;i++){if(a->c[i])la[na++]=i; if(b->c[i])lb[nb++]=i;}
  for(int i=0;i<na;i++)for(int j=0;j<nb;j++) if(!(la[i]&lb[j])) r.c[la[i]|lb[j]]^=1;
  *o=r;}
static int iszero(const el*a){for(int i=0;i<4096;i++)if(a->c[i])return 0;return 1;}
static vec comp(const el*a,int deg){vec v;memset(&v,0,sizeof v);
  for(int i=0;i<4096;i++)if(a->c[i]){ if(__builtin_popcount(i)!=deg){printf("DEGREE ERROR\n");} int k=idx[i]; v.w[k>>6]|=(u64)1<<(k&63);} return v;}
typedef struct { int nw, rank; int has[960]; vec pv[960]; u128 tg[960]; } elim;
static void ereset(elim*e,int nbits){e->nw=(nbits+63)/64;e->rank=0;memset(e->has,0,sizeof e->has);}
static int lead(const vec*v,int nw){for(int i=nw-1;i>=0;i--)if(v->w[i])return i*64+63-__builtin_clzll(v->w[i]);return -1;}
/* reduce v; returns 1 if nonzero remainder (left in *v) */
static int ered(const elim*e,vec*v,u128*t){int h;
  while((h=lead(v,e->nw))>=0){ if(!e->has[h])return 1; for(int i=0;i<e->nw;i++)v->w[i]^=e->pv[h].w[i]; *t^=e->tg[h]; }
  return 0;}
/* full reduction (also below non-pivot leading bits): returns 1 if v is NOT in the span */
static int eadd(elim*e,vec v,u128 t,u128*kt){
  if(ered(e,&v,&t)){int h=lead(&v,e->nw);e->has[h]=1;e->pv[h]=v;e->tg[h]=t;e->rank++;return 1;}
  if(kt)*kt=t; return 0;}
static elim E1,E2;
static el monom(int m){el a;zero(&a);a.c[m]=1;return a;}
static int popc(int x){return __builtin_popcount(x);}
int main(void){
  /* index tables */
  for(int m=0;m<4096;m++){idx[m]=cntdeg[popc(m)]++;}
  {int k=0;for(int i=0;i<12;i++)for(int j=i+1;j<12;j++)pairmask[k++]=(1<<i)|(1<<j);}
  const char*ms[8]={"13918220","818701580","35184506306580","9077567999967512","2199291691032","2305843558969770508","9126805516","576460769483818004"};
  for(int i=0;i<8;i++){u128 v=0;for(const char*p=ms[i];*p;p++)v=v*10+(*p-'0'); zero(&F[i]);
    for(int k=0;k<66;k++)if((v>>k)&1)F[i].c[pairmask[k]]=1; if(v>>66)printf("MASK TOO LONG\n");}
  zero(&Q);for(int a=0;a<3;a++)for(int b=0;b<3;b++)Q.c[(1<<a)|(1<<(3+b))|(1<<(6+(a+b)%3))|(1<<(9+(a+2*b)%3))]=1;
  /* T0: witness */
  {el s,t;zero(&s);for(int i=0;i<4;i++){mul(&F[2*i],&F[2*i+1],&t);addto(&s,&t);} addto(&s,&Q);
   printf("T0 mu(H*)=Q: %s\n",iszero(&s)?"yes":"NO");}
  for(int a=0;a<256;a++){zero(&UE[a]);for(int i=0;i<8;i++)if(a>>i&1)addto(&UE[a],&F[i]);}
  {ereset(&E1,66);for(int i=0;i<8;i++)eadd(&E1,comp(&F[i],2),0,0);printf("T0 dim U = %d\n",E1.rank);}
  /* T1: ranks of mu_j, j=2..6; kernel of mu_4 */
  for(int j=2;j<=6;j++){ereset(&E1,cntdeg[2*j]);int n=0,ker=0;u128 kt=0,k1=0;
    for(int s=0;s<256;s++)if(popc(s)==j){el p=monom(0);int pos=0;u128 tag=0;
      for(int i=0;i<8;i++)if(s>>i&1)mul(&p,&F[i],&p);
      /* tag = position among j-subsets (only needed for j=4) */
      for(int s2=0;s2<s;s2++)if(popc(s2)==j)pos++; tag=(u128)1<<pos; n++;
      if(!eadd(&E1,comp(&p,2*j),tag,&k1)){ker++;kt=k1;}}
    printf("T1 j=%d: Lambda^j U dim %d, rank %d, kernel %d\n",j,n,E1.rank,ker);
    if(j==4){u128 g=0;int sup=0;
      for(int a=0;a<4;a++)for(int b=a+1;b<4;b++){int s=(3<<(2*a))|(3<<(2*b));int pos=0;for(int s2=0;s2<s;s2++)if(popc(s2)==4)pos++;g|=(u128)1<<pos;}
      {int pos=0;for(int s=0;s<256;s++)if(popc(s)==4){if(kt>>pos&1)sup|=s;pos++;}}
      printf("T1 kernel generator == gamma_2(H*): %s ; union of its index sets 0x%x\n",kt==g?"yes":"NO",sup);}
  }
  /* precompute a*e_m in degree 4, M = mu_2(Lambda^2 U), Q f_i f_j f_k */
  static vec AE[256][66]; static vec Mv[28]; vec Qv=comp(&Q,4);
  for(int a=1;a<256;a++)for(int m=0;m<66;m++){el e=monom(pairmask[m]),p;mul(&UE[a],&e,&p);AE[a][m]=comp(&p,4);}
  {int n=0;for(int i=0;i<8;i++)for(int j=i+1;j<8;j++){el p;mul(&F[i],&F[j],&p);Mv[n++]=comp(&p,4);}}
  static u128 T3[56]; static int T3s[56];
  {int n=0;for(int s=0;s<256;s++)if(popc(s)==3){el p=Q;for(int i=0;i<8;i++)if(s>>i&1)mul(&p,&F[i],&p);vec v=comp(&p,10);T3[n]=((u128)v.w[1]<<64)|v.w[0];T3s[n]=s;n++;}
   ereset(&E1,66);for(int i=0;i<56;i++){vec v;memset(&v,0,sizeof v);v.w[0]=(u64)T3[i];v.w[1]=(u64)(T3[i]>>64);eadd(&E1,v,0,0);}
   printf("T3 rank of Lambda^3 U -> Lambda^10 V (times Q): %d\n",E1.rank);}
  /* T2: equation (1) for all subspaces of dimension 1,2,3; T3 necessary triple products */
  static int surv[64][3]; int nsurv=0;
  for(int d=1;d<=3;d++){long cnt=0; int hint[40]={0},hr[200]={0}; long qin=0,qabc0=0;
    for(int a=1;a<256;a++)for(int b=(d>=2?a+1:0);b<(d>=2?256:1);b++)for(int c=(d>=3?b+1:0);c<(d>=3?256:1);c++){
      if(d>=2){ if((a^b)<b) continue; }           /* b minimal in b+<a>; a<b */
      if(d>=3){ int ok=1; int sp[4]={0,a,b,a^b}; for(int k=1;k<4;k++)if((c^sp[k])<c)ok=0; if(!ok)continue; }
      /* a is the minimum of the space, b the minimum outside <a>, c the minimum outside <a,b>?  check */
      { int g[3]={a,b,c},mn=256; for(int k=1;k<(1<<d);k++){int v=0;for(int i=0;i<d;i++)if(k>>i&1)v^=g[i]; if(v==0)goto next; if(v<mn)mn=v;} if(mn!=a)goto next;
        if(d==3){int m2=256;for(int k=1;k<8;k++){int v=0;for(int i=0;i<3;i++)if(k>>i&1)v^=g[i]; if(v!=a&&v<m2)m2=v;} if(m2!=b)goto next;} }
      cnt++;
      ereset(&E1,495);
      {int g[3]={a,b,c};for(int i=0;i<d;i++)for(int m=0;m<66;m++)eadd(&E1,AE[g[i]][m],0,0);}
      int r1=E1.rank; {vec q=Qv;u128 t=0; if(!ered(&E1,&q,&t))qin++;}
      for(int i=0;i<28;i++)eadd(&E1,Mv[i],0,0);
      hint[28+r1-E1.rank]++; hr[r1]++;
      if(d==3){ u128 v=0; for(int n=0;n<56;n++){int s=T3s[n],p[3],k=0;for(int i=0;i<8;i++)if(s>>i&1)p[k++]=i;
          int x[3][3];int g[3]={a,b,c};for(int r=0;r<3;r++)for(int q=0;q<3;q++)x[r][q]=g[r]>>p[q]&1;
          int det=(x[0][0]&((x[1][1]&x[2][2])^(x[1][2]&x[2][1])))^(x[0][1]&((x[1][0]&x[2][2])^(x[1][2]&x[2][0])))^(x[0][2]&((x[1][0]&x[2][1])^(x[1][1]&x[2][0])));
          if(det)v^=T3[n];}
        if(v==0){qabc0++; if(nsurv<64){surv[nsurv][0]=a;surv[nsurv][1]=b;surv[nsurv][2]=c;nsurv++;}} }
      next:;
    }
    printf("T2 d=%d: %ld subspaces; dim(M cap LE) histogram:",d,cnt);for(int i=0;i<40;i++)if(hint[i])printf(" %d:%d",i,hint[i]);
    printf(" ; dim LE histogram:");for(int i=0;i<200;i++)if(hr[i])printf(" %d:%d",i,hr[i]);
    printf(" ; Q in LE for %ld",qin); if(d==3)printf(" ; QABC=0 for %ld",qabc0); printf("\n");
  }
  /* T3: the surviving J */
  {int pairs=0,jwith=0,khist[70]={0},pinCE=0,solv=0,classes=0;
   for(int s=0;s<nsurv;s++){int g[3]={surv[s][0],surv[s][1],surv[s][2]};int any=0;
    /* direct recheck of QABC = 0 */
    {el p;mul(&Q,&UE[g[0]],&p);mul(&p,&UE[g[1]],&p);mul(&p,&UE[g[2]],&p);if(!iszero(&p))printf("RECHECK FAILED\n");}
    for(int k=1;k<8;k++){int C=0;for(int i=0;i<3;i++)if(k>>i&1)C^=g[i];
      /* A,B: two elements of J independent modulo C */
      int A=0,B=0;for(int k2=1;k2<8&&!B;k2++){int v=0;for(int i=0;i<3;i++)if(k2>>i&1)v^=g[i]; if(v==C)continue; if(!A)A=v; else if(v!=(A^C))B=v;}
      el qab;mul(&Q,&UE[A],&qab);mul(&qab,&UE[B],&qab);
      ereset(&E2,495);for(int m=0;m<4096;m++)if(popc(m)==6){el e=monom(m),p;mul(&UE[C],&e,&p);eadd(&E2,comp(&p,8),0,0);}
      {vec v=comp(&qab,8);u128 t=0;if(ered(&E2,&v,&t))continue;}
      pairs++;any=1;
      el P,ab;mul(&UE[A],&UE[B],&ab);P=Q;addto(&P,&ab);
      /* P in C E ? */
      ereset(&E2,495);for(int m=0;m<66;m++)eadd(&E2,AE[C][m],0,0);
      {vec v=comp(&P,4);u128 t=0;if(!ered(&E2,&v,&t))pinCE++;}
      /* K_C(P) */
      ereset(&E2,924);for(int m=0;m<4096;m++)if(popc(m)==4){el e=monom(m),p;mul(&UE[C],&e,&p);eadd(&E2,comp(&p,6),0,0);}
      u128 kb[66];int nk=0;
      for(int m=0;m<66;m++){el e=monom(pairmask[m]),p;mul(&P,&e,&p);u128 kt;if(!eadd(&E2,comp(&p,6),(u128)1<<m,&kt))kb[nk++]=kt;}
      khist[nk]++;
      /* C itself in K_C(P)? */
      {u128 ct=0;for(int m=0;m<66;m++)if(UE[C].c[pairmask[m]])ct|=(u128)1<<m;int in=0;for(int z=1;z<(1<<nk)&&nk<=10;z++){u128 v=0;for(int i=0;i<nk;i++)if(z>>i&1)v^=kb[i];if(v==ct)in=1;} if(!in)printf("C NOT IN K_C(P)\n");
       if(nk>10){printf("large K_C(P)\n");continue;}
       for(int z=1;z<(1<<nk);z++){u128 v=0;for(int i=0;i<nk;i++)if(z>>i&1)v^=kb[i]; if(v==ct)continue; classes++;
         el Fe;zero(&Fe);for(int m=0;m<66;m++)if(v>>m&1)Fe.c[pairmask[m]]=1;
         ereset(&E1,495);for(int m=0;m<66;m++)eadd(&E1,AE[C][m],0,0);
         for(int m=0;m<66;m++){el e=monom(pairmask[m]),p;mul(&Fe,&e,&p);eadd(&E1,comp(&p,4),0,0);}
         vec pv=comp(&P,4);u128 t=0;if(!ered(&E1,&pv,&t))solv++;}}
    } jwith+=any;}
   printf("T3 J with QABC=0: %d ; (J,C) with QAB in C Lambda^6: %d on %d distinct J ; dim K_C(P) histogram:",nsurv,pairs,jwith);
   for(int i=0;i<70;i++)if(khist[i])printf(" %d:%d",i,khist[i]);
   printf(" ; P in CE: %d ; elements F of K_C(P) outside {0,C} tested: %d ; solvable FG=P mod CE: %d\n",pinCE,classes,solv);}
  /* T4: LB23, all planes of U */
  {int hist[70]={0},big=0,fail=0,ok=0; static el KB[66];
   for(int a=1;a<256;a++)for(int b=a+1;b<256;b++){ if((a^b)<b)continue;
     el qab;mul(&Q,&UE[a],&qab);mul(&qab,&UE[b],&qab);
     ereset(&E2,66);u128 kb[66];int nk=0;
     for(int m=0;m<66;m++){el e=monom(pairmask[m]),p;mul(&qab,&e,&p);u128 kt;if(!eadd(&E2,comp(&p,10),(u128)1<<m,&kt))kb[nk++]=kt;}
     hist[nk]++; if(nk<6)continue; big++;
     for(int i=0;i<nk;i++){zero(&KB[i]);for(int m=0;m<66;m++)if(kb[i]>>m&1)KB[i].c[pairmask[m]]=1;}
     ereset(&E1,495);for(int i=0;i<nk;i++)for(int j=i+1;j<nk;j++){el p;mul(&KB[i],&KB[j],&p);eadd(&E1,comp(&p,4),0,0);}
     vec q=Qv;u128 t=0; if(ered(&E1,&q,&t))fail++; else {ok++;printf("T4 survivor plane a=%d b=%d dim K_J=%d rank mu(Lambda^2 K_J)=%d fiber dim=%d\n",a,b,nk,E1.rank,nk*(nk-1)/2-E1.rank);}
   }
   printf("T4 dim K_J histogram:");for(int i=0;i<70;i++)if(hist[i])printf(" %d:%d",i,hist[i]);
   printf(" ; planes with dim>=6: %d ; Q not in mu(Lambda^2 K_J): %d ; survivors: %d\n",big,fail,ok);}
  return 0;}
