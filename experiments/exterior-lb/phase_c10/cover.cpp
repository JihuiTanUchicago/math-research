#include <cstdint>
#include <iostream>
#include <fstream>
#include <vector>
#include <array>
#include <map>
#include <algorithm>
#include <cassert>
using namespace std; using U=uint64_t;
struct Lin {array<U,64>b{}; void add(U x){while(x){int i=63-__builtin_clzll(x);if(b[i])x^=b[i];else{b[i]=x;return;}}} U red(U x)const{for(int i=63;i>=0;i--)if((x>>i&1)&&b[i])x^=b[i];return x;}};
struct Eq {array<U,29>b{};int m;bool add(U x){while(x&((1ull<<m)-1)){int i=63-__builtin_clzll(x&((1ull<<m)-1));if(b[i])x^=b[i];else{b[i]=x;return true;}}return !x;} bool add(const Eq& q){for(int i=0;i<m;i++)if(q.b[i]&&!add(q.b[i]))return false;return true;}};
struct Data{int n,m,k;vector<int> pair,tri;int ix[256];vector<vector<U>> w;Data(int n):n(n){for(int a=0;a<n;a++)for(int b=a+1;b<n;b++)pair.push_back((1<<a)|(1<<b));for(int a=0;a<n;a++)for(int b=a+1;b<n;b++)for(int c=b+1;c<n;c++){int v=(1<<a)|(1<<b)|(1<<c);ix[v]=tri.size();tri.push_back(v);}m=pair.size();k=tri.size();w.resize(n,vector<U>(m));for(int i=0;i<n;i++)for(int j=0;j<m;j++)if(!(pair[j]>>i&1))w[i][j]=1ull<<ix[pair[j]|(1<<i)];}
 U wedge(int a,U f){U z=0;for(int i=0;i<n;i++)if(a>>i&1)for(int j=0;j<m;j++)if(f>>j&1)z^=w[i][j];return z;}};
bool test(Data& D,const vector<U>& B,array<U,3> T, bool& single){Lin L;for(U q:B)for(int i=0;i<D.n;i++)L.add(D.wedge(1<<i,q));for(U &t:T)t=L.red(t);vector<vector<Eq>> all;for(U t:T)if(t){all.emplace_back();}
 if(all.empty()){single=true;return true;}
 for(int a=1;a<(1<<D.n);a++){
  vector<U> cols(D.m);Lin I;for(int j=0;j<D.m;j++){cols[j]=L.red(D.wedge(a,1ull<<j));I.add(cols[j]);}
  int k=0;for(U t:T)if(t){auto &v=all[k++];if(I.red(t))continue;Eq E{};E.m=D.m;for(int r=0;r<D.k;r++){U row=(t>>r&1)<<D.m;for(int j=0;j<D.m;j++)row|=(cols[j]>>r&1)<<j;assert(E.add(row));}v.push_back(E);}
 }
 for(auto &v:all)if(v.empty()){single=false;return false;}single=true;
 sort(all.begin(),all.end(),[](auto &a,auto& b){return a.size()<b.size();});
 auto dfs=[&](auto&& self, int i, Eq e)->bool{if(i==(int)all.size())return true;for(auto &q:all[i]){auto f=e;if(f.add(q)&&self(self,i+1,f))return true;}return false;};Eq z{};z.m=D.m;return dfs(dfs,0,z);
}
int main(){Data d7(7),d8(8);ifstream in("cover-input.txt");int lam,c,orbit,n,dim;long long cnt=0,one=0,pass=0;map<pair<int,int>,array<long long,4>> stat;ofstream out("cover-survivors.txt");while(in>>lam>>c>>orbit>>n>>dim){vector<U>B(dim);array<U,3>T;for(auto& x:B)in>>x;for(auto& x:T)in>>x;bool single=false;bool yes=test(n==7?d7:d8,B,T,single);auto& s=stat[{lam,c}];s[0]++;s[1]+=single;s[2]+=yes;s[3]=orbit;cnt++;one+=single;pass+=yes;if(yes){out<<lam<<' '<<c<<' '<<orbit<<' '<<n<<' '<<dim;for(U x:B)out<<' '<<x;for(U x:T)out<<' '<<x;out<<'\n';} }
 long long cases=0,orbits=0;for(auto [k,s]:stat){if(s[2]){cases+=s[3];orbits++;}if(k.second==0)cout<<"c=0 orbit "<<k.first<<" completions "<<s[0]<<" individual "<<s[1]<<" common "<<s[2]<<" weight "<<s[3]<<'\n';}cout<<"total completions "<<cnt<<" all individual "<<one<<" common "<<pass<<" remaining orbits "<<orbits<<" weighted cases "<<cases<<'\n';return 0;}
