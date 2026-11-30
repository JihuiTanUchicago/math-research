// Exact necessary-condition search for one complete translation orbit.
// g++ -O3 -std=c++17 search.cpp -o search
// ./search p k model [window]    model A,B,C,D or random
// -DRELAXED checks only four-partite coefficients, deliberately omitting pure zero.
#include <bits/stdc++.h>
using namespace std;
using U=uint64_t; using U128=__uint128_t;
struct Bits {
 array<U,16> a{};
 void flip(int i){assert(i<1024);a[i/64]^=1ull<<(i%64);}
 Bits& operator^=(const Bits& b){for(int i=0;i<16;i++)a[i]^=b.a[i];return *this;}
 int hi()const{for(int i=15;i>=0;i--)if(a[i])return i*64+63-__builtin_clzll(a[i]);return -1;}
};
struct Lin {
 array<Bits,1024> b{};array<U128,1024> w{};int rank=0;
 void add(Bits a,U128 v){int j;while((j=a.hi())>=0){if(b[j].hi()<0){b[j]=a;w[j]=v;rank++;return;}a^=b[j];v^=w[j];}}
 bool solve(Bits a,U128& v){v=0;int j;while((j=a.hi())>=0){if(b[j].hi()<0)return false;a^=b[j];v^=w[j];}return true;}
};
int p,k,n,window;vector<array<int,2>> ed;vector<vector<int>> options,cub,qua;vector<int> targ;map<U,int> ci,qi;
long long leaves=0,pureok=0,cov=0;int best=0;ofstream rec;
U bit(int i){return 1ull<<i;}
U translate(U v,int s){U r=0;while(v){int i=__builtin_ctzll(v);v&=v-1;int g=i/p,j=i%p;r|=bit(g*p+(j+(g==2?2:1)*s)%p);}return r;}
int orb(U v,map<U,int>&ids){U m=v;for(int s=1;s<p;s++)m=min(m,translate(v,s));auto it=ids.find(m);if(it!=ids.end())return it->second;int x=ids.size();ids[m]=x;return x;}
int row_of(int u,int v){int g=u/p,h=v/p,a=u%p,b=v%p;if(g==h)return -1;int r=g==0?(h==1?b-a:b-2*a):2*a-b;return (r%p+p)%p;}
void prep(bool all_quartics){
 cub.assign(ed.size(),vector<int>(n,-1));qua.assign(ed.size(),vector<int>(ed.size(),-1));
 for(int i=0;i<(int)ed.size();i++){auto [u,v]=ed[i];U q=bit(u)|bit(v);
  for(int j=0;j<n;j++)if(!(q&bit(j)))cub[i][j]=orb(q|bit(j),ci);
  if(all_quartics)for(int j=0;j<(int)ed.size();j++){U r=bit(ed[j][0])|bit(ed[j][1]);if(!(q&r))qua[i][j]=orb(q|r,qi);}
 }
 for(int a=0;a<k;a++)targ.push_back(orb(bit(0)|bit(p+a)|bit(2*p+a),ci));assert(ci.size()<=1024);
}
void eval(vector<int>&P,vector<int>&Q,bool known_pure_zero=false){
 leaves++;if(P.empty())return;
#ifndef RELAXED
 if(!known_pure_zero){vector<int> t;for(int a:P)for(int b:Q)if(qua[a][b]>=0)t.push_back(qua[a][b]);sort(t.begin(),t.end());for(int i=0,j;i<(int)t.size();i=j){for(j=i+1;j<(int)t.size()&&t[j]==t[i];j++);if((j-i)&1)return;}}
#endif
 pureok++;Lin L;
 for(int j=0;j<2*n;j++){Bits v;auto &R=j<n?Q:P;for(int a:R)if(cub[a][j%n]>=0){
#ifdef RELAXED
 if(ed[a][0]/p==ed[a][1]/p||(j%n)/p==ed[a][0]/p||(j%n)/p==ed[a][1]/p)continue;
#endif
 v.flip(cub[a][j%n]);}L.add(v,U128(1)<<j);}
 vector<U128> sols;int c=0;for(int i=0;i<k;i++){Bits v;v.flip(targ[i]);U128 s;if(L.solve(v,s)){c++;sols.push_back(s);}else sols.push_back(0);}
 if(c>best){best=c;cout<<"best "<<best<<" at "<<leaves<<" pureok "<<pureok<<endl;}
 if(c==k){cov++;rec<<P.size()<<' '<<Q.size();for(int i:P)rec<<' '<<i;for(int i:Q)rec<<' '<<i;for(auto s:sols)rec<<' '<<(U)s<<' '<<(U)(s>>64);rec<<'\n';}
}
void go(int i,vector<int>&P,vector<int>&Q){if(i==k){eval(P,Q);return;}for(int a:options[i]){P.push_back(a);go(i+1,P,Q);P.pop_back();if(i){Q.push_back(a);go(i+1,P,Q);Q.pop_back();}}}
void modelA(){
 options.resize(k);for(int a=0;a<k;a++)for(int b=0;b<window;b++){int y=b,z=p+(a+b)%p,w=2*p+(a+2*b)%p;for(auto q:{array<int,2>{y,z},{y,w},{z,w}}){options[a].push_back(ed.size());ed.push_back(q);}}
 prep(true);vector<int>P,Q;go(0,P,Q);
 cout<<"A p "<<p<<" k "<<k<<" window "<<window<<" leaves "<<leaves<<" pureok "<<pureok<<" full coverage "<<cov<<" best "<<best<<" cubic orbits "<<ci.size()<<endl;
}
void modelB(){
 vector<int> yz(k);vector<vector<int>> zw(k,vector<int>(k));
 for(int i=0;i<k;i++){yz[i]=ed.size();ed.push_back({0,p+i});for(int j=0;j<k;j++){zw[i][j]=ed.size();ed.push_back({p+i,2*p+j});}}
 prep(true);
 for(int z=1;z<(1<<k);z++)for(int zp=0;zp<(1<<k);zp++)for(int w=0;w<(1<<k);w++){vector<int>P,Q;for(int i=0;i<k;i++){if(z>>i&1){P.push_back(yz[i]);for(int j=0;j<k;j++)if(w>>j&1)Q.push_back(zw[i][j]);}if(zp>>i&1)Q.push_back(yz[i]);}eval(P,Q);}
 cout<<"B p "<<p<<" k "<<k<<" leaves "<<leaves<<" pureok "<<pureok<<" full coverage "<<cov<<" best "<<best<<" cubic orbits "<<ci.size()<<endl;
}
void modelC(){
 vector<vector<int>> id(n,vector<int>(n,-1));for(int i=0;i<n;i++)for(int j=i+1;j<n;j++){id[i][j]=ed.size();ed.push_back({i,j});}
 prep(false);long long sets=0,pass=0,seedspan=0;
 for(int a=0;a<n;a++)for(int b=a+1;b<n;b++)for(int c=b+1;c<n;c++)for(int d=c+1;d<n;d++){if(a%p)continue;sets++;int vs[4]={a,b,c,d};vector<int>E,rows;int cover=0;
  for(int i=0;i<4;i++)for(int j=i+1;j<4;j++){E.push_back(id[vs[i]][vs[j]]);int r=row_of(vs[i],vs[j]);rows.push_back(r);if(r>=0&&r<k)cover|=1<<r;}if(cover!=(1<<k)-1)continue;pass++;
  for(int i:E)for(int j:E){U q=bit(ed[i][0])|bit(ed[i][1]),r=bit(ed[j][0])|bit(ed[j][1]);if(!(q&r))qua[i][j]=orb(q|r,qi);}
  for(int m=1;m<64;m++)for(int l=0;l<64;l++){if(l&&(m>=l||(m^l)<l))continue;int cv=0;vector<int>P,Q;for(int i=0;i<6;i++){if(m>>i&1)P.push_back(E[i]);if(l>>i&1)Q.push_back(E[i]);if(((m|l)>>i&1)&&rows[i]>=0&&rows[i]<k)cv|=1<<rows[i];}if(cv!=(1<<k)-1)continue;seedspan++;eval(P,Q);}
 }
 cout<<"C p "<<p<<" k "<<k<<" coordinate sets "<<sets<<" line cover sets "<<pass<<" spans tested "<<seedspan<<" pureok "<<pureok<<" full coverage "<<cov<<" best "<<best<<endl;
}
void modelD(){
 vector<int> vars={0,1};for(int g=1;g<3;g++)for(int j=0;j<k;j++)vars.push_back(g*p+j);int N=vars.size();vector<vector<int>> id(n,vector<int>(n,-1));for(int i:vars)for(int j:vars)if(i<j){id[i][j]=ed.size();ed.push_back({i,j});}
 prep(true);long long sets=0,pass=0,seedspan=0;
 for(int a=0;a<N;a++)for(int b=a+1;b<N;b++)for(int c=b+1;c<N;c++)for(int d=c+1;d<N;d++)for(int f=d+1;f<N;f++){sets++;int vs[5]={vars[a],vars[b],vars[c],vars[d],vars[f]};vector<int>E,rows;int cover=0;
  for(int i=0;i<5;i++)for(int j=i+1;j<5;j++){E.push_back(id[vs[i]][vs[j]]);int r=row_of(vs[i],vs[j]);rows.push_back(r);if(r>=0&&r<k)cover|=1<<r;}if(cover!=(1<<k)-1)continue;pass++;
  map<int,int> loc;for(int i:E)for(int j:E)if(qua[i][j]>=0&&!loc.count(qua[i][j])){int z=loc.size();loc[qua[i][j]]=z;}assert(loc.size()<=5);
  int covmask[1024]={};for(int m=1;m<1024;m++){int j=__builtin_ctz((unsigned)m);covmask[m]=covmask[m&(m-1)];if(rows[j]>=0&&rows[j]<k)covmask[m]|=1<<rows[j];}
  for(int m=1;m<1024;m++){int B[5]={},wit[5]={};vector<int> ker;
   for(int j=0;j<10;j++){int col=0,v=1<<j;for(int i=0;i<10;i++)if((m>>i&1)&&qua[E[i]][E[j]]>=0)col^=1<<loc[qua[E[i]][E[j]]];while(col){int pp=31-__builtin_clz(col);if(B[pp]){col^=B[pp];v^=wit[pp];}else{B[pp]=col;wit[pp]=v;break;}}if(!col)ker.push_back(v);}
   int l=0;for(int t=0;t<(1<<ker.size());t++){if(t)l^=ker[__builtin_ctz((unsigned)t)];if(l&&(m>=l||(m^l)<l))continue;if(covmask[m|l]!=(1<<k)-1)continue;vector<int>P,Q;for(int i=0;i<10;i++){if(m>>i&1)P.push_back(E[i]);if(l>>i&1)Q.push_back(E[i]);}seedspan++;eval(P,Q);}
  }
 }
 cout<<"D p "<<p<<" k "<<k<<" coordinate sets "<<sets<<" line cover sets "<<pass<<" pure spans tested "<<seedspan<<" pureok "<<pureok<<" full coverage "<<cov<<" best "<<best<<endl;
}
void modelRandom(int trials){
 mt19937_64 rng(20261130+100*p+k);for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)ed.push_back({i,j});prep(false);
 auto wedge=[&](U a,U b){vector<int> r;for(int i=0;i<(int)ed.size();i++){auto[u,v]=ed[i];if((((a>>u)&(b>>v))^((a>>v)&(b>>u)))&1)r.push_back(i);}return r;};
 long long cover=0;
 for(int it=0;it<trials;it++){vector<int>vars(n);iota(vars.begin(),vars.end(),0);shuffle(vars.begin(),vars.end(),rng);vars.resize(2*k+1);
  if(it%2==0){vars.clear();vars.push_back(0);for(int i=0;i<k;i++){vars.push_back(p+i);vars.push_back(2*p+i);}}
  U v[4]={};for(int j=0;j<4;j++)for(int i:vars)if(rng()%100<30)v[j]|=bit(i);
  auto P=wedge(v[0],v[1]),R=wedge(v[0],v[2]),S=wedge(v[1],v[3]);vector<int>Q;set_symmetric_difference(R.begin(),R.end(),S.begin(),S.end(),back_inserter(Q));if(P.empty())continue;
  int mask=0;for(int j:P){auto[u,w]=ed[j];int r=row_of(u,w);if(r>=0&&r<k)mask|=1<<r;}for(int j:Q){auto[u,w]=ed[j];int r=row_of(u,w);if(r>=0&&r<k)mask|=1<<r;}if(mask!=(1<<k)-1)continue;cover++;eval(P,Q,true);if(cov)break;
 }
 cout<<"random p "<<p<<" k "<<k<<" samples "<<trials<<" full line coverage "<<cover<<" full cubic coverage "<<cov<<" best "<<best<<endl;
}
int main(int argc,char**argv){assert(argc>=4);p=atoi(argv[1]);k=atoi(argv[2]);n=3*p;string mode=argv[3];window=argc>4?atoi(argv[4]):2;
 string file=mode+"-"+to_string(p)+"-"+to_string(k);
#ifdef RELAXED
 file="relaxed-"+file;
#endif
 if(mode=="A")file+="-"+to_string(window);rec.open(file+".txt");
 if(mode=="A")modelA();else if(mode=="B")modelB();else if(mode=="C")modelC();else if(mode=="D")modelD();else if(mode=="random")modelRandom(argc>4?atoi(argv[4]):100000);else assert(false);return 0;
}
