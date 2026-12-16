// CIE-1 inheritance engine, extended from HEART-1 with invented operations (chunks). A chain of generations, each with its own stream of new tasks. Knowledge = which operation tends to follow which, counted from the engine's own finds.
// A task: 4 shown and 8 hidden input/output examples of a hidden chain of operations. Search tries likelier chains first and never expands a value twice.
// 1 unit = 1 operation on 1 shown example. Learning is charged too: 1 unit per symbol counted and per table cell, at every rebuild.
#include <bits/stdc++.h>
using namespace std; typedef string V; typedef vector<int> P; typedef long long ll;
typedef unsigned long long u64; struct Rng{u64 s; Rng(u64 x):s(x*0x9E3779B97F4A7C15ull+1){for(int i=0;i<5;i++)n();} u64 n(){u64 z=(s+=0x9E3779B97F4A7C15ull);z=(z^z>>30)*0xBF58476D1CE4E5B9ull;z=(z^z>>27)*0x94D049BB133111EBull;return z^z>>31;} int r(int k){return n()%k;} double u(){return (n()>>11)*0x1.0p-53;}
 double g(double a){ // Gamma(a), a>=1 (Marsaglia-Tsang)
  double d=a-1/3.,c=1/sqrt(9*d); for(;;){double x=sqrt(-2*log(1-u()))*cos(6.283185307179586*u()),v=1+c*x; if(v<=0)continue; v=v*v*v; if(log(1-u())<.5*x*x+d-d*v+d*log(v)) return d*v;}}
 double beta(double a,double b){double x=g(a),y=g(b); return x/(x+y);} };
static int q(int x){return max(-99,min(99,x));}
typedef signed char sc; enum{SEQ,WORD,GRID}; const int NO=20;
static V op(int d,int o,const V&v){ V r=v; int n=v.size(); auto at=[&](int i){return (int)(sc)v[i];};
 if(d==SEQ) switch(o){
  case 0: reverse(r.begin(),r.end()); break; case 1: sort(r.begin(),r.end(),[](char a,char b){return (sc)a<(sc)b;}); break;
  case 2: for(char&c:r)c=-(sc)c; break; case 3: for(char&c:r)c=abs((int)(sc)c); break; case 4: for(char&c:r)c=q((sc)c+1); break; case 5: for(char&c:r)c=q((sc)c-1); break;
  case 6: for(char&c:r)c=q(2*(sc)c); break; case 7: for(char&c:r)c=(sc)c>>1; break; case 8: r=n?v.substr(1):v; break; case 9: r=n?v.substr(0,n-1):v; break;
  case 10:{int s=0; for(char&c:r){s+=(sc)c; c=q(s);}} break; case 11: r=""; for(int i=0;i+1<n;i++)r+=(char)q(at(i+1)-at(i)); break;
  case 12: r=""; for(char c:v)if((sc)c%2==0)r+=c; break; case 13: r=""; for(char c:v)if((sc)c>0)r+=c; break; case 14: r=""; for(char c:v)if(r.find(c)==V::npos)r+=c; break;
  case 15: r=n?v.substr(1)+v[0]:v; break; case 16: for(char&c:r)c=(((sc)c%5)+5)%5; break; case 17: r=(v+v).substr(0,12); break; case 18: r=""; for(int i=0;i<n;i+=2)r+=v[i]; break; default: for(char&c:r)c=q((sc)c*(sc)c); }
 else if(d==WORD) switch(o){ // letters 0..7
  case 0: reverse(r.begin(),r.end()); break; case 1: sort(r.begin(),r.end()); break; case 2: sort(r.rbegin(),r.rend()); break; case 3: r=""; for(char c:v)if(r.find(c)==V::npos)r+=c; break;
  case 4: r=n?v.substr(1)+v[0]:v; break; case 5: r=n?v[n-1]+v.substr(0,n-1):v; break; case 6: r=n?v.substr(1):v; break; case 7: r=n?v.substr(0,n-1):v; break;
  case 8: r=(v+v).substr(0,12); break; case 9: r=""; for(int i=0;i<n;i+=2)r+=v[i]; break; case 10: if(n)swap(r[0],r[n-1]); break; case 11: for(char&c:r)c=(c+1)%8; break; case 12: for(char&c:r)c=(c+7)%8; break;
  case 13: r=""; for(char c:v)if(c%4)r+=c; break; case 14: r=""; for(char c:v)if(r.empty()||r.back()!=c)r+=c; break; case 15: {V t(v.rbegin(),v.rend()); r=(v+t).substr(0,12);} break;
  case 16: for(int i=0;i+1<n;i+=2)swap(r[i],r[i+1]); break; case 17: r=""; for(char c:v)if(c>=4)r+=c; break; case 18: r=v.substr(0,(n+1)/2); break; default: r=v.substr(n/2); }
 else { auto G=[&](int y,int x)->char{return y<0||x<0||y>3||x>3?0:v[4*y+x];};  // 4x4, colours 0..3
  for(int y=0;y<4;y++)for(int x=0;x<4;x++){ char&c=r[4*y+x]; char a=v[4*y+x]; bool e=y==0||x==0||y==3||x==3; switch(o){
   case 0:c=G(3-x,y);break; case 1:c=G(y,3-x);break; case 2:c=G(3-y,x);break; case 3:c=G(x,y);break; case 4:c=G(y,x+1);break; case 5:c=G(y,x-1);break; case 6:c=G(y+1,x);break; case 7:c=G(y-1,x);break;
   case 8:c=a?a%3+1:0;break; case 9:c=a==1?2:a==2?1:a;break; case 10:c=a?0:1;break; case 11:c=max(a,G(y,3-x));break; case 12:c=max(a,G(3-y,x));break; case 13:c=e?0:a;break; case 14:c=e?a:0;break;
   case 15:c=a==3?0:a;break; case 16:c=a&&(!G(y-1,x)||!G(y+1,x)||!G(y,x-1)||!G(y,x+1))?a:0;break; case 17:c=a?a:max(G(y,x-1),G(y-1,x));break; default:break; } }
  if(o==18)for(int x=0;x<4;x++){V t; for(int y=0;y<4;y++)if(v[4*y+x])t+=v[4*y+x]; for(int y=0;y<4;y++)r[4*y+x]=y<4-(int)t.size()?0:t[y-4+t.size()];}
  if(o==19)for(int y=0;y<4;y++)sort(r.begin()+4*y,r.begin()+4*y+4); }
 return r; }
static V input(int d,Rng&g){ V v; if(d==SEQ){int n=4+g.r(5); while(n--)v+=(char)(g.r(19)-9);} else if(d==WORD){int n=4+g.r(6); while(n--)v+=(char)g.r(8);} else for(int i=0;i<16;i++)v+=(char)(g.r(2)?1+g.r(3):0); return v;}
static V chain_(int d,const P&p,V v){for(int o:p)v=op(d,o,v); return v;}
struct Task{V x[12],y[12]; P c;};
const int MX=8,TK=NO+1+MX; // symbols: 0..19 given operations, 20 = start, 21.. = operations invented by joining steps that recur in the engine's own finds
struct Know{ vector<pair<double,int>> nx[2*TK]; vector<P> mac; vector<int> use; bool shape=false; ll cost=0; // with shape: separate tables before and after the first invented operation
 Know(const vector<const vector<P>*>&F,int*order,double kb,bool inv=false,bool sh=false,const vector<P>*given=nullptr):shape(sh){ vector<P> C; for(auto*S:F)for(auto&c:*S)C.push_back(c);
  if(given)for(auto&m:*given){ int id=NO+1+mac.size(); mac.push_back(m); for(auto&c:C){P r; for(size_t i=0;i<c.size();){ cost++; if(i+m.size()<=c.size()&&equal(m.begin(),m.end(),c.begin()+i)){r.push_back(id);i+=m.size();} else r.push_back(c[i++]);} c=r;} } // inventions received as finished operations
  if(inv){ double f[NO]={0},T=0; for(auto&c:C)for(int z:c){if(z<NO)f[z]++;T++;cost++;}
   while((int)mac.size()<MX){ map<P,double> n; for(auto&c:C)for(int L=2;L<=3;L++)for(int i=0;i+L<=(int)c.size();i++){P q(c.begin()+i,c.begin()+i+L); cost++; if(*max_element(q.begin(),q.end())<NO)n[q]++;}
    P best; double bg=0; for(auto&[q,k]:n){ if(k<3)continue; double e=log(k/T); for(int z:q)e-=log(f[z]/T); double g=k*e-q.size()*log(20.); if(g>bg){bg=g;best=q;} } if(best.empty())break;
    int id=NO+1+mac.size(); mac.push_back(best); for(auto&c:C){P r; for(size_t i=0;i<c.size();){ if(i+best.size()<=c.size()&&equal(best.begin(),best.end(),c.begin()+i)){r.push_back(id);i+=best.size();} else r.push_back(c[i++]);} c=r;} } }
  int M=mac.size(),N=NO+M,U=sh?2:1; static double f[2][TK],b[2*TK][TK],t[2*TK]; memset(f,0,sizeof f);memset(b,0,sizeof b);memset(t,0,sizeof t); double n[2]={0,0};
  use.assign(M,0); for(auto&c:C){int a=NO,u=0; for(int z:c){ if(z>NO)use[z-NO-1]++; f[u][z]++;b[a+u*TK][z]++;t[a+u*TK]++;n[u]++;a=z;cost++; if(sh&&z>NO)u=1;}}
  for(int u=0;u<U;u++)for(int a=0;a<NO+1+M;a++){auto&X=nx[a+u*TK]; for(int i=0;i<N;i++){int z=i<NO?order[i]:i+1; X.push_back({-log((b[a+u*TK][z]+kb*(f[u][z]+1)/(n[u]+N))/(t[a+u*TK]+kb)),z});} stable_sort(X.begin(),X.end(),[](auto&l,auto&r){return l.first<r.first;});} if(n[0])cost+=U*(N+1)*N; } };
struct Node{V v; P p; double base; int prev;}; struct Ent{double c; int tick,id,j; bool operator<(const Ent&o)const{return c!=o.c?c>o.c:tick>o.tick;}};
static V pack(V*a){V s; for(int i=0;i<4;i++){s+=(char)(a[i].size()+100); s+=a[i];} return s;}
static bool solve(int d,const Task&T,const Know&K,ll lim,P&out,ll&u){ u=0; V goal=pack((V*)T.y),s0=pack((V*)T.x); unordered_set<V> seen; seen.reserve(4096); seen.insert(s0); vector<Node> N; N.reserve(1024); vector<Ent> hv; hv.reserve(4096); priority_queue<Ent> h(less<Ent>(),move(hv)); int tick=0;
 N.push_back({s0,{},0,NO}); h.push({K.nx[NO][0].first,0,0,0}); V x,w;
 while(!h.empty()){ Ent e=h.top(); h.pop(); int pv=N[e.id].prev; auto&nx=K.nx[pv]; double base=N[e.id].base; if(e.j+1<(int)nx.size())h.push({base+nx[e.j+1].first,++tick,e.id,e.j+1});
  int o=nx[e.j].second; P one{o}; const P&st=o>NO?K.mac[o-NO-1]:one; if(N[e.id].p.size()+st.size()>7)continue; if(u+4*(ll)st.size()>lim){u=lim; return false;} const V&ev=N[e.id].v; w.clear(); size_t k=0; for(int i=0;i<4;i++){int n=(unsigned char)ev[k]-100; x.assign(ev,k+1,n); V r=chain_(d,st,x); k+=1+n; w+=(char)(r.size()+100); w+=r;} u+=4*st.size();
  if(!seen.insert(w).second)continue; if(w==goal){out=N[e.id].p; out.insert(out.end(),st.begin(),st.end()); return true;} double b=base+nx[e.j].first; if(N[e.id].p.size()<6){P p=N[e.id].p; p.insert(p.end(),st.begin(),st.end()); int cx=o+(K.shape&&(o>NO||pv>=TK)?TK:0); N.push_back({w,move(p),b,cx}); h.push({b+K.nx[cx][0].first,++tick,(int)N.size()-1,0});} } return false;}
int main(int ac,char**av){ // heart domain world seed0 seed1 gens tasks limit mult
 int d=atoi(av[1]); string w=av[2]; int GE=atoi(av[5]),NT=atoi(av[6]); ll L=atoll(av[7]); int MU=atoi(av[8]); const int BL=25;
 for(int s=atoi(av[3]);s<=atoi(av[4]);s++){ Rng pr(777+d),g(1000003ull*s+97*d+(w[0]*256+w[1])); vector<V> pb; for(int i=0;i<40;i++)pb.push_back(input(d,pr)); auto beh=[&](const P&p){V r; for(auto&x:pb){V y=chain_(d,p,x); r+=(char)(y.size()+100); r+=y;} return r;}; auto distinct=[&](const P&p){set<V> z; for(auto&x:pb)z.insert(chain_(d,p,x)); return (int)z.size();};
  set<V> easy; easy.insert(beh({})); set<V> one; for(int a=0;a<NO;a++){one.insert(beh({a})); for(int b=0;b<NO;b++)easy.insert(beh({a,b}));} for(auto&x:one)easy.insert(x);
  auto block=[&]{for(;;){P c; int n=2+g.r(2); while(n--)c.push_back(g.r(NO)); V b=beh(c); if(distinct(c)>=8&&b!=beh({})&&!one.count(b))return c;}};
  // Each hidden block gets one pool of tasks, filled first and then shuffled, so later generations are not left with the harder ones.
  const bool flat=w=="FLAT"; const int need=flat?GE*NT:(GE*NT+4)/5+2; set<V> used; struct Pool{vector<Task> t; size_t at=0; P b;}; const bool DUMP=getenv("DUMP"); vector<string> BL_;
  auto pool=[&](Pool&Q)->bool{ Q=Pool(); P b=flat?P():block(); Q.b=b; set<V> mine; ll tries=0; while((int)Q.t.size()<need){ if(++tries>60ll*need+4000)return false; P c; int n=1+g.r(2),i=g.r(n+1);
    if(flat){for(int j=0,m=n+2+g.r(2);j<m;j++)c.push_back(g.r(NO));} else for(int j=0;j<=n;j++){if(j==i)c.insert(c.end(),b.begin(),b.end()); if(j<n)c.push_back(g.r(NO));}
    V h=beh(c); if(used.count(h)||mine.count(h)||easy.count(h)||distinct(c)<8)continue; Task T; set<V> z; for(int i=0;i<12;i++){T.x[i]=input(d,g);T.y[i]=chain_(d,c,T.x[i]); if(i<4)z.insert(T.y[i]);} if(z.size()<3)continue; mine.insert(h); T.c=c; Q.t.push_back(T);}
   used.insert(mine.begin(),mine.end()); for(int i=need-1;i>0;i--)swap(Q.t[i],Q.t[g.r(i+1)]); return true;};
  int nb=flat?1:5,redraw=0; vector<Pool> B(nb); auto fill=[&](Pool&Q){while(!pool(Q))redraw++;}; for(auto&Q:B)fill(Q); vector<vector<Task>> G(GE);
  for(int k=0;k<GE;k++){ if(k&&w=="DRIFT")fill(B[(k-1)%5]); if(k&&w=="SWITCH")for(auto&Q:B)fill(Q); {string z; for(auto&Q:B){for(int o:Q.b)z+=(char)(97+o); z+=",";} BL_.push_back(z);} for(int i=0;i<NT;i++){Pool&Q=B[i%nb]; G[k].push_back(Q.t[Q.at++]);} for(int i=NT-1;i>0;i--)swap(G[k][i],G[k][g.r(i+1)]); }
  if(redraw)fprintf(stderr,"redrew %d blocks: %d %s %d\n",redraw,d,w.c_str(),s);
  int ord[NO]; iota(ord,ord+NO,0); for(int i=NO-1;i>0;i--)swap(ord[i],ord[g.r(i+1)]); auto kv=[](const char*n,double d){const char*e=getenv(n); return e?atof(e):d;}; // how far single counts are trusted over pair counts, chosen per version on development seeds
  const double KF_=kv("KF",4),KA_=kv("KA",30),KIF=kv("KIF",30),KIN=kv("KIN",100); Know K0({},ord,4);
  auto good=[&](const Task&T,const P&p){for(int i=4;i<12;i++)if(chain_(d,p,T.x[i])!=T.y[i])return false; return true;}; auto show=[](const P&p){string r; for(int o:p)r+=(char)('a'+o); return r;};
  if(DUMP){ auto str=[](const V&v){string r; for(size_t i=0;i<v.size();i++)r+=(i?",":"")+to_string((int)(sc)v[i]); return r;};
   for(int k=0;k<GE;k++){ printf("B\t%d\t%s\t%d\t%d\t%s\n",d,w.c_str(),s,k,BL_[k].c_str()); for(int i=0;i<NT;i++){Task&T=G[k][i]; printf("T\t%d\t%s\t%d\t%d\t%d\t%s\t",d,w.c_str(),s,k,i,show(T.c).c_str()); for(int j=0;j<12;j++)printf("%s%s>%s",j?"|":"",str(T.x[j]).c_str(),str(T.y[j]).c_str()); puts("");} } continue; }
  vector<vector<tuple<bool,ll,P>>> N(GE); // never-learn answers, searched to MU times the limit so any equal-work limit can be read off afterwards
  for(int k=0;k<GE;k++){ printf("R\t%d\t%s\t%d\tNEVER\t%d\t0\t",d,w.c_str(),s,k); for(auto&T:G[k]){P p;ll u;bool r=solve(d,T,K0,L*MU,p,u); N[k].push_back({r,u,p}); printf("%d:%lld:%s ",r?good(T,p)?1:-1:0,u,r?show(p).c_str():"");} puts(""); }
  vector<string> AR; {stringstream ss(getenv("ARMS")?getenv("ARMS"):"FRESH,ALL,LAST,GUARD,META,TRUE,INVF,INV,EVO,TRUEI,SHAPEF,SHAPE,EVO2,META2,TRUES"); string x; while(getline(ss,x,','))AR.push_back(x);}
  for(string arm:AR){ clock_t t0=clock(); vector<P> past,last,heir; double tr[4][2]={{1,1},{1,1},{1,1},{1,1}}; Rng r(31ull*s+arm[0]*7+arm[1]+(arm=="EVO2"||arm=="META2"||arm=="EVOF"?77:0)+1000*d+w[1]);
   for(int k=0;k<GE;k++){ vector<P> F; ll learn=0; string line,ch; for(auto&t:tr)for(double&x:t)x=arm=="META"||arm=="META2"?1+(x-1)/4:1; unique_ptr<Know> KF,KA,KI; const bool sh=arm=="SHAPEF"||arm=="SHAPE"||arm=="EVO2"||arm=="META2"||arm=="TRUES"||arm=="EVOF"||arm=="HAND"; vector<P> tru;
    for(int i=0;i<(int)G[k].size();i++){ if(i%BL==0){ if(arm=="HAND"){KI.reset(new Know({&F},ord,KIF,true,sh,&heir));learn+=KI->cost;} bool gm=arm=="EVOF"||arm=="GUARD"||arm=="META"||(arm=="EVO"||arm=="EVO2"||arm=="META2"); if((arm=="INVF"||arm=="SHAPEF"||arm=="EVOF")){KI.reset(new Know({&F},ord,KIF,true,sh));learn+=KI->cost;} if((arm=="INV"||arm=="SHAPE")||(arm=="EVO"||arm=="EVO2"||arm=="META2")){KI.reset(new Know({&past,&F},ord,KIN,true,sh));learn+=KI->cost;} if((arm=="TRUEI"||arm=="TRUES")){KI.reset(new Know({&past,&tru},ord,KIN,true,sh));} if(arm=="FRESH"||gm){KF.reset(new Know({&F},ord,KF_));learn+=KF->cost;} if(arm=="ALL"||(gm&&arm!="EVOF")){KA.reset(new Know({&past,&F},ord,KA_));learn+=KA->cost;} if(arm=="LAST"){KA.reset(new Know({&last,&F},ord,KA_));learn+=KA->cost;} if(arm=="TRUE"){KA.reset(new Know({&past,&tru},ord,KA_));} }
     int o=arm=="FRESH"?1:arm=="HAND"||(arm=="INVF"||arm=="SHAPEF")||(arm=="INV"||arm=="SHAPE")||(arm=="TRUEI"||arm=="TRUES")?3:2; if(arm=="GUARD"||arm=="META"||(arm=="EVO"||arm=="EVO2"||arm=="META2")||arm=="EVOF"){double best=-1; for(int j=0;j<((arm=="EVO"||arm=="EVO2"||arm=="META2")||arm=="EVOF"?4:3);j++){if(j==2&&arm=="EVOF")continue; double x=r.beta(tr[j][0],tr[j][1]); if(x>best){best=x;o=j;}}}
     P p;ll u;bool ok; if(o==0){ok=get<0>(N[k][i])&&get<1>(N[k][i])<=L;u=min(get<1>(N[k][i]),L);p=get<2>(N[k][i]);} else ok=solve(d,G[k][i],o==1?*KF:o==3?*KI:*KA,L,p,u);
     tr[o][ok?0:1]++; if(ok)F.push_back(p); tru.push_back(G[k][i].c); ch+=(char)('0'+o); line+=to_string(ok?good(G[k][i],p)?1:-1:0)+":"+to_string(u)+":"+(ok?show(p):"")+" "; }
    if(arm=="HAND"){KI.reset(new Know({&F},ord,KIF,true,sh,&heir)); learn+=KI->cost; heir.clear(); for(size_t i=0;i<KI->mac.size();i++)if(KI->use[i])heir.push_back(KI->mac[i]);} // a received invention that no find used is retired
    string mm; if(KI)for(auto&q:KI->mac)mm+=show(q)+","; if(arm=="TRUE"||(arm=="TRUEI"||arm=="TRUES"))F=tru; past.insert(past.end(),F.begin(),F.end()); last=F; printf("R\t%d\t%s\t%d\t%s\t%d\t%lld\t%s\t%s\t%s\n",d,w.c_str(),s,arm.c_str(),k,learn,line.c_str(),arm=="GUARD"||arm=="META"||(arm=="EVO"||arm=="EVO2"||arm=="META2")||arm=="EVOF"?ch.c_str():"",mm.c_str()); } fprintf(stderr,"CPU\t%d\t%s\t%d\t%s\t%.2f\n",d,w.c_str(),s,arm.c_str(),double(clock()-t0)/CLOCKS_PER_SEC); }
  fflush(stdout); } }
