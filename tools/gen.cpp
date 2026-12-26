// NxN cat puzzles: a block is matched when it slides onto its cat (its own cat is not an obstacle). Matching only frees space,
// so matching whenever possible is always safe; "park" counts blocks that must first be moved aside.
#include <bits/stdc++.h>
using namespace std;
#ifndef MIN
#define MIN 3 // fewest slides worth keeping
#endif
#ifndef SZ
#define SZ 6
#endif
const int COLORS=SZ==6?7:8,N=SZ; // build with -DSZ=7 for the bigger board
typedef unsigned __int128 M;mt19937 R;int rnd(int n){return R()%n;}
struct P{M m;int h,w,col;M touch,near;};M bit(int r,int c){return (M)1<<(r*N+c);}
M occ0;vector<P> b;long nodes;
// flood of positions; returns true if it can touch its cat; steps = path length
bool reach(int i,int p,M occ,vector<int>&out,int&steps){static int seen[N*N],st=0,ds[N*N];occ&=~b[i].touch;st++;out.clear();out.push_back(p);seen[p]=st;ds[p]=0;
 for(size_t q=0;q<out.size();q++){int x=out[q],r=x/N,c=x%N;if((b[i].m<<x)&b[i].touch){steps=ds[x];return true;}
  int d[4][2]={{1,0},{-1,0},{0,1},{0,-1}};for(auto&e:d){int a=r+e[0],z=c+e[1];if(a<0||z<0||a+b[i].h>N||z+b[i].w>N)continue;int y=a*N+z;if(seen[y]==st||((b[i].m<<y)&occ))continue;seen[y]=st;ds[y]=ds[x]+1;out.push_back(y);}}return false;}
typedef vector<signed char> S;
M occOf(const S&s,int ex){M o=occ0;for(size_t i=0;i<s.size();i++)if((int)i!=ex&&s[i]>=0)o|=b[i].m<<s[i];return o;}
bool solve(S s,int&park,int&waves,int&len){park=waves=len=0;vector<int>o;int k;
 for(;;){bool any=false,left=false;vector<int> rm;for(size_t i=0;i<s.size();i++)if(s[i]>=0){left=true;if(reach(i,s[i],occOf(s,i),o,k)){rm.push_back(i);len+=k;any=true;}}
  if(!left)return true;if(any){for(int i:rm)s[i]=-1;waves++;continue;}
  set<S> seen{s};vector<pair<S,int>> q{{s,0}};bool f=false;
  for(size_t h=0;h<q.size()&&!f;h++){auto cur=q[h];if(cur.second>=4)break;
   for(size_t i=0;i<s.size()&&!f;i++)if(cur.first[i]>=0){reach(i,cur.first[i],occOf(cur.first,i),o,k);auto ps=o;for(size_t t=1;t<ps.size()&&!f;t++){S n=cur.first;n[i]=ps[t];if(!seen.insert(n).second)continue;if(seen.size()>2500)return false;
     for(size_t j=0;j<n.size();j++)if(n[j]>=0&&j!=i&&reach(j,n[j],occOf(n,j),o,k)){f=true;s=n;park+=cur.second+1;break;}
     if(!f)q.push_back({n,cur.second+1});}}}
  if(!f)return false;}}
int main(int c,char**a){R.seed(atoi(a[1]));double T=atof(a[2]);auto t0=chrono::steady_clock::now();map<array<int,3>,int> kept;
 const vector<vector<pair<int,int>>> SH={{{0,0},{0,1}},{{0,0},{0,1},{0,2}},{{0,0},{1,0},{1,1}},{{0,0},{0,1},{1,0},{1,1}},{{0,0},{1,0},{2,0},{2,1}},{{0,1},{1,1},{2,1},{2,0}},{{0,0},{0,1},{0,2},{1,1}},{{0,1},{0,2},{1,0},{1,1}},{{0,0},{0,1},{1,1},{1,2}},{{0,0},{0,1},{0,2},{0,3}}};
 while(chrono::duration<double>(chrono::steady_clock::now()-t0).count()<T){
  int n=N==6?3+rnd(4):5+rnd(4),w=1+rnd(N),m=n<6?n:max(4,n-rnd(3));if(m>COLORS)m=COLORS;string g(N*N,'.');int style=rnd(3);
  for(int k=0,t=0;k<w&&t<300;t++){int r=rnd(N),q=rnd(N),h=rnd(2),L=1+rnd(4);for(int i=0;i<L;i++){int y=h?r:r+i,x=h?q+i:q;if(y>=N||x>=N)break;int z[2]={y*N+x,style==2?(N-1-y)*N+N-1-x:y*N+N-1-x};for(int j=0;j<(style?2:1);j++)if(g[z[j]]=='.')g[z[j]]='#',k++;}}
  occ0=0;for(int i=0;i<N*N;i++)if(g[i]=='#')occ0|=(M)1<<i;vector<int> cat;vector<int> cols(COLORS);iota(cols.begin(),cols.end(),0);shuffle(cols.begin(),cols.end(),R);
  for(int t=0;t<200&&(int)cat.size()<m;t++){int p=rnd(N*N);if(g[p]!='.')continue;bool near=false;for(int z:cat)if(abs(z/N-p/N)+abs(z%N-p%N)<3)near=true;if(near)continue;g[p]='a'+cols[cat.size()];cat.push_back(p);occ0|=(M)1<<p;}
  if((int)cat.size()<m)continue;b.clear();S s;M occ=occ0;string cs;bool ok=true;
  for(int i=0;i<n&&ok;i++){ok=false;for(int t=0;t<60;t++){auto sh=SH[rnd(SH.size())];int ro=rnd(4);int mr=9,mc=9;for(auto&e:sh){for(int k=0;k<ro;k++)e={e.second,-e.first};}for(auto&e:sh)mr=min(mr,e.first),mc=min(mc,e.second);P p;p.m=0;p.h=p.w=0;for(auto&e:sh){int y=e.first-mr,x=e.second-mc;p.m|=bit(y,x);p.h=max(p.h,y+1);p.w=max(p.w,x+1);}
    int q=i<m?i:rnd(m),z=cat[q],y=z/N,x=z%N;p.col=cols[q];p.touch=bit(y,x);p.near=0;if(y)p.near|=bit(y-1,x);if(y<N-1)p.near|=bit(y+1,x);if(x)p.near|=bit(y,x-1);if(x<N-1)p.near|=bit(y,x+1);
    int r=rnd(N+1-p.h),cc=rnd(N+1-p.w);M u=p.m<<(r*N+cc);if(u&(occ|p.near))continue;occ|=u;b.push_back(p);s.push_back(r*N+cc);cs+=char('a'+p.col);for(int k=0;k<N*N;k++)if(u>>k&1)g[k]='0'+i;ok=true;break;}}
  if(!ok)continue;int pk,wv,len;if(!solve(s,pk,wv,len))continue;if(wv==0)continue;int W=count(g.begin(),g.end(),'#');array<int,3> key{n,pk,wv};if(n+pk<MIN||kept[key]>=40)continue;kept[key]++;
  printf("%d %d %d %d %d %s %s\n",n,pk,wv,len,W,g.c_str(),cs.c_str());}
}
