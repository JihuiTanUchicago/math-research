/* Round 1499: weighted T-CERT. Per pivot edge e = uv the coefficient
   c^e(j,m) = sum_{|U|=m+1, u,v in U} ([r(U-v)>=2j] + [r(U-u)>=2j] - 2[r(U)>=2j+2]) + sum_{|U|=m+2, u,v in U} ([r(U-u-v)>=2j] - [r(U)>=2j+2]),
   so that c(j,m) = sum_e c^e(j,m) (R529). Tests, for all j, m: (MIN) sum of c^e over the edges minimizing (d_u-1)(d_v-1) is >= 0;
   (SINGLE) some single edge has c^e(j,m) >= 0 for all j, m; (UNIF) sum over all edges >= 0.
   Usage: r1499_wcert N (all labelled graphs)  or  r1499_wcert N codesfile. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
static int N,P,pu[300],pv[300];
static int rk(const int*adj,int U){int rows[24],k=0,idx[24];for(int i=0;i<N;i++)if(U>>i&1)idx[k++]=i;
 for(int a=0;a<k;a++){int m=0;for(int b=0;b<k;b++)if(adj[idx[a]]>>idx[b]&1)m|=1<<b;rows[a]=m;}
 int r=0;for(int bit=0;bit<k;bit++){int p=-1;for(int i=r;i<k;i++)if(rows[i]>>bit&1){p=i;break;}if(p<0)continue;
 int t=rows[r];rows[r]=rows[p];rows[p]=t;for(int i=0;i<k;i++)if(i!=r&&(rows[i]>>bit&1))rows[i]^=rows[r];r++;}return r;}
static unsigned char *r; long graphs=0,failMIN=0,failSINGLE=0,failUNIF=0;
static void dograph(const int*adj){ int full=(1<<N)-1; for(int U=0;U<=full;U++)r[U]=rk(adj,U); if(!r[full])return; graphs++;
 int R=r[full]/2, deg[24]; for(int i=0;i<N;i++)deg[i]=__builtin_popcount(adj[i]);
 int ne=0,eu[200],ev[200],key[200],kmin=1<<30; for(int t=0;t<P;t++)if(adj[pu[t]]>>pv[t]&1){eu[ne]=pu[t];ev[ne]=pv[t];key[ne]=(deg[pu[t]]-1)*(deg[pv[t]]-1);if(key[ne]<kmin)kmin=key[ne];ne++;}
 static long ce[200][13][25]; for(int e=0;e<ne;e++)for(int j=0;j<=R;j++)for(int m=0;m<=N;m++)ce[e][j][m]=0;
 for(int e=0;e<ne;e++){ int u=eu[e],v=ev[e],uv=(1<<u)|(1<<v);
  for(int U=0;U<=full;U++){ if((U&uv)!=uv)continue; int s=__builtin_popcount(U);
   for(int j=1;j<=R;j++){ int big=r[U]>=2*j+2;
    if(s-1>=0) ce[e][j][s-1]+=(r[U&~(1<<v)]>=2*j)+(r[U&~(1<<u)]>=2*j)-2*big;
    if(s-2>=0) ce[e][j][s-2]+=(r[U&~uv]>=2*j)-big; } } }
 int okMIN=1,okUNIF=1,anySingle=0;
 for(int j=1;j<=R;j++)for(int m=0;m<=N;m++){ long smin=0,su=0; for(int e=0;e<ne;e++){su+=ce[e][j][m]; if(key[e]==kmin)smin+=ce[e][j][m];}
   if(smin<0)okMIN=0; if(su<0)okUNIF=0; }
 for(int e=0;e<ne&&!anySingle;e++){ int ok=1; for(int j=1;j<=R&&ok;j++)for(int m=0;m<=N;m++)if(ce[e][j][m]<0){ok=0;break;} if(ok)anySingle=1; }
 if(!okMIN){failMIN++; if(failMIN<=3){printf("MIN fails, edges:");for(int e=0;e<ne;e++)printf(" %d-%d",eu[e],ev[e]);printf("\n");}
   /* polynomial test: min over t in (0,50] of sum_m cmin(j,m) t^m / (1+t)^N, and of the best single pivot */
   double worstmin=1e9,worstbest=1e9;
   for(int it=1;it<=5000;it++){ double t=it*0.01; double best_e=-1e9;
     for(int j=1;j<=R;j++){ double sm=0; for(int m=0;m<=N;m++){ long smin=0; for(int e=0;e<ne;e++) if(key[e]==kmin) smin+=ce[e][j][m]; sm+=smin*pow(t,m)/pow(1+t,N);} if(sm<worstmin)worstmin=sm; }
     for(int e=0;e<ne;e++){ double we=1e9; for(int j=1;j<=R;j++){ double sm=0; for(int m=0;m<=N;m++) sm+=ce[e][j][m]*pow(t,m)/pow(1+t,N); if(sm<we)we=sm; } if(we>best_e)best_e=we; }
     if(best_e<worstbest)worstbest=best_e; }
   /* C1377 check: f(q) = sum_S q^|S| (1-q)^(N-|S|) 2^(-r(S)/2) versus (1 - q^2/2)^(r/2) */
   static long H[25][25]; for(int a=0;a<=N;a++)for(int b=0;b<=N;b++)H[a][b]=0; for(int U=0;U<=full;U++)H[__builtin_popcount(U)][r[U]]++;
   double worstratio=0; for(int it=1;it<=1000;it++){ double q=it*0.001,f=0; for(int a=0;a<=N;a++)for(int b=0;b<=N;b++)if(H[a][b])f+=H[a][b]*pow(q,a)*pow(1-q,N-a)*pow(2,-b/2.0);
     double bd=pow(1-q*q/2,r[full]/2.0); if(f/bd>worstratio)worstratio=f/bd; }
   /* C1382 check: P(rank(A_S)/2 >= j) >= P(Bin(R, q^2) >= j) */
   double dommin=1e9,domq=0; int domj=0; for(int it=1;it<=1000;it++){ double q=it*0.001; double pr[25]={0};
     for(int a=0;a<=N;a++)for(int b=0;b<=N;b++)if(H[a][b])pr[b/2]+=H[a][b]*pow(q,a)*pow(1-q,N-a);
     double tailA=0,bin[25],p2=q*q; for(int k=0;k<=R;k++){ double c=1; for(int i=0;i<k;i++)c=c*(R-i)/(i+1); bin[k]=c*pow(p2,k)*pow(1-p2,R-k);} 
     for(int jj=R;jj>=1;jj--){ tailA+=pr[jj]; double tb=0; for(int k=jj;k<=R;k++)tb+=bin[k]; double mg=(tailA-tb)/(tb>0?tb:1); if(mg<dommin){dommin=mg;domq=q;domj=jj;} } }
   printf("  C1382 domination: min relative margin %.3e at q = %.3f, j = %d\n",dommin,domq,domj);
   if(getenv("DUMP")){ FILE*df=fopen(getenv("DUMP"),"a"); fprintf(df,"GRAPH %d %d %d\n",N,R,ne); for(int e=0;e<ne;e++){fprintf(df,"E %d %d %d\n",eu[e],ev[e],key[e]); for(int j=1;j<=R;j++){for(int m=0;m<=N;m++)fprintf(df,"%ld ",ce[e][j][m]); fprintf(df,"\n");}} fclose(df); }
   printf("  min_t of minimal-key polynomial: %.3e; min_t of best single pivot polynomial (max over pivots): %.3e; C1377 max f/bound on q grid: %.12f\n",worstmin,worstbest,worstratio); }
 if(!anySingle)failSINGLE++; if(!okUNIF)failUNIF++; }
int main(int argc,char**argv){N=atoi(argv[1]);P=0;for(int u=0;u<N;u++)for(int v=u+1;v<N;v++){pu[P]=u;pv[P]=v;P++;}
 r=malloc(1<<N);
 if(argc==2){for(long code=1;code<(1L<<P);code++){int adj[24]={0};for(int t=0;t<P;t++)if(code>>t&1){adj[pu[t]]|=1<<pv[t];adj[pv[t]]|=1<<pu[t];}dograph(adj);}}
 else{FILE*f=fopen(argv[2],"r");char line[4096];while(fgets(line,sizeof line,f)){int adj[24]={0};int u,v,off=0,k;char*p=line;while(sscanf(p,"%d-%d%n",&u,&v,&k)==2){adj[u]|=1<<v;adj[v]|=1<<u;p+=k;}dograph(adj);}}
 printf("N=%d graphs=%ld: uniform certificate fails %ld; minimal-key certificate fails %ld; no single-pivot certificate %ld\n",N,graphs,failUNIF,failMIN,failSINGLE);
}
