// C++17. Each row has one mean and an arbitrary short list of order statistics.
#include <algorithm>
#include <cmath>
#include <iomanip>
#include <iostream>
#include <vector>
using namespace std;
using R=long double;
constexpr R EPS=1e-15L;
const R T=powl(10.L,.3L);
R energy(int milli){return powl(10.L,milli/10000.L);}
struct Line {
    R a,b;
    bool strict=false;
    R val(R x)const{return a*x+b;}
};
struct Interval {
    R lo,hi;
    bool left=false,right=false,ok=true;
    // Apply ax <= b, possibly strict.
    void apply(R a,R b,bool strict=false){
        if(a==0){
            if(b<0||(strict&&b==0))ok=false;
            return;
        }
        R x=b/a;
        if(a>0){
            if(x<hi-EPS){hi=x;right=strict;}
            else if(fabsl(x-hi)<=EPS){hi=min(hi,x);right|=strict;}
        }else{
            if(x>lo+EPS){lo=x;left=strict;}
            else if(fabsl(x-lo)<=EPS){lo=max(lo,x);left|=strict;}
        }
    }
    bool empty()const{return !ok||lo>hi+EPS||((left||right)&&lo>=hi-EPS);}
};
struct Result {
    int first=-1,last=-1,number=0,bestm=-1;
    R inf=2,sup=-1,c05=2,c1=2,c15=2,bestz=0;
    void print()const{
        cout<<first<<' '<<last<<' '<<number<<' '<<inf<<' '<<sup<<' '<<c05<<' '<<c1<<' '<<c15<<' '<<bestm<<' '<<bestz<<'\n';
    }
};

Result solve(int N,int eq,int err,int bottom,int top,vector<pair<int,int>> percent){
    vector<int> a(N+1,bottom),b(N+1,top);
    for(auto [r,v]:percent){
        for(int i=1;i<=r;++i)a[i]=max(a[i],v-err);
        for(int i=r;i<=N;++i)b[i]=min(b[i],v+err);
    }
    for(int i=1;i<=N;++i)if(a[i]>b[i])return {};
    vector<R> A(N+1),B(N+1),ap(N+1),bp(N+1),as(N+1),bs(N+1);
    vector<int> turnsA,turnsB;
    for(int i=1;i<=N;++i){
        if(i>1&&a[i]!=a[i-1])turnsA.push_back(i-1);
        if(i>1&&b[i]!=b[i-1])turnsB.push_back(i-1);
        A[i]=a[i]==a[i-1]&&i>1? A[i-1]:energy(a[i]-eq);
        B[i]=b[i]==b[i-1]&&i>1? B[i-1]:energy(b[i]-eq);
        ap[i]=ap[i-1]+A[i];
        bp[i]=bp[i-1]+B[i];
    }
    for(int i=N;i>0;--i){
        as[i-1]=as[i]+A[i];
        bs[i-1]=bs[i]+B[i];
    }
    Result out;
    Interval base{energy(-err),energy(err)};
    for(int m=0;m*T<N;++m){
        Interval iv=base;
        if(m)iv.apply(-B[m],-T,true);
        iv.apply(A[m+1],T);
        if(iv.empty())continue;
        vector<Line> lower{{ap[m],0},{-bs[m],(R)N},{0,N-(N-m)*T}};
        if(m)lower.push_back({0,m*T,true});
        for(int r:turnsA)if(r<m)lower.push_back({ap[r],(m-r)*T,true});
        for(int s:turnsB)if(s>m)lower.push_back({-bs[s],N-(s-m)*T});
        Line up[]={{bp[m],0},{-as[m],(R)N}};
        for(auto l:lower)for(auto u:up)iv.apply(l.a-u.a,u.b-l.b,l.strict);
        if(iv.empty())continue;
        R H=1e30,Z=0;
        auto candidate=[&](R z){
            if(z<iv.lo-EPS||z>iv.hi+EPS)return;
            R h=0;
            for(auto l:lower)h=max(h,l.val(z));
            if(h<H){H=h;Z=z;}
        };
        candidate(iv.lo);candidate(iv.hi);
        for(auto l:lower)for(auto u:lower)if(l.a>0&&u.a<0)
            candidate((u.b-l.b)/(l.a-u.a));
        R z=max(iv.lo,min(iv.hi,N/(bp[m]+as[m])));
        R upper=min(up[0].val(z),up[1].val(z));
        if(out.first<0)out.first=m;
        out.last=m;out.number++;
        out.inf=min(out.inf,H/N);
        out.sup=max(out.sup,upper/N);
        out.c05=min(out.c05,(H-.5L*m)/N);
        if((H-m)/N<out.c1){out.c1=(H-m)/N;out.bestm=m;out.bestz=Z;}
        out.c15=min(out.c15,(H-1.5L*m)/N);
    }
    return out;
}
int main(){
    ios::sync_with_stdio(false);
    cout<<setprecision(16);
    int n,eq,er,mn,mx,r;
    while(cin>>n>>eq>>er>>mn>>mx>>r){
        vector<pair<int,int>> vec(r);
        for(auto &p:vec)cin>>p.first>>p.second;
        solve(n,eq,er,mn,mx,vec).print();
    }
}
