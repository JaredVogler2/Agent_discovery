// Reviewer cross-check using integer lower-envelope propagation.
#include <bits/stdc++.h>
using namespace std;
using Vec=array<int,6>;
struct Mesh {
    int n,cap,full;
    vector<pair<int,int>> arcs,types;
    vector<int> sources;
    Vec l,u;
    long long feasible=0,tests=0,diff=0,simfail=0,both=0,cuts=0;
    Mesh(int size,int cap_,int cols):n(size),cap(cap_*size),full((1<<size)-1){
        for(int a=0;a<n;a++)for(int b=0;b<n;b++)
            if(abs(a%cols-b%cols)+abs(a/cols-b/cols)==1)arcs.emplace_back(a,b);
        for(int a=1;a<=full;a++)if(n==4||!(a&(a-1))||(cols==3&&a==33))sources.push_back(a);
        if(n==4){
            for(int i=0;i<=2;i++)for(int j=i;j<=2;j++)types.emplace_back(i,j);
        }else types={{0,0},{1,1},{2,2},{3,3},{4,4},{5,5},{0,5},{1,3}};
    }
    bool mincut(int s,Vec& h) {
        h=l;
        for(int k=0;k<n;k++){
            bool changed=false;
            for(auto [a,b]:arcs){
                int value=h[a]+(((s>>a)&1)&&!((s>>b)&1)?1:-cap);
                if(value>h[b]){
                    if(value>u[b])return false;
                    h[b]=value;
                    changed=true;
                }
            }
            if(!changed)return true;
        }
        return false;
    }
    int reach(int source,Vec base,Vec top){
        int m=source;
        for(int k=0;k<n;k++)for(auto [a,b]:arcs)
            if((m>>a&1)&&base[a]>=top[b])m|=1<<b;
        return m;
    }
    void direct(int i,Vec& h,Vec& forced, int& blocked,int& surfaces){
        if(i<n){
            for(h[i]=l[i];h[i]<=u[i];++h[i]){
                bool ok=true;
                for(auto [a,b]:arcs)if(a==i&&b<i&&abs(h[a]-h[b])>cap)ok=false;
                if(ok)direct(i+1,h,forced,blocked,surfaces);
            }
            return;
        }
        ++surfaces;
        int next[4]={};
        for(auto [a,b]:arcs)if(h[a]>=h[b])next[a]|=1<<b;
        for(int a=0;a<4;++a)forced[a]&=next[a];
        for(int s:sources){
            int m=s;
            for(int k=0;k<4;++k)for(int a=0;a<4;++a)if(m>>a&1)m|=next[a];
            I4[s]&=m;
            Ach4[s]|=1<<m;
            if(m==s)blocked|=1<<s;
        }
    }
    int I4[16],Ach4[16];
    void process(){
        Vec bottom={},top=u,h={};
        bool open=mincut(0,bottom);
        Vec forced;
        forced.fill(full);
        int surfaces=0,blocked=0;
        if(n==4){
            fill(I4,I4+16,full);
            fill(Ach4,Ach4+16,0);
            direct(0,h,forced,blocked,surfaces);
            assert(open==(surfaces>0));
        }
        if(!open)return;
        ++feasible;
        for(int k=0;k<n;k++)for(auto [a,b]:arcs)top[a]=min(top[a],top[b]+cap);
        bool can[64]={};
        for(int m=1;m<=full;++m){
            can[m]=mincut(m,h);
            cuts+=can[m];
            if(n==4)assert(can[m]==bool(blocked>>m&1));
        }
        if(n==4)for(auto [a,b]:arcs)assert((bottom[a]>=top[b])==bool(forced[a]>>b&1));
        for(int s:sources){
            ++tests;
            int always=full;
            for(int m=s;m<=full;m=(m+1)|s)if(can[m])always&=m;
            int f=reach(s,bottom,top);
            assert((always&f)==f);
            if(n==4){
                assert(always==I4[s]);
                assert(can[always]==bool(Ach4[s]>>always&1));
            }
            diff+=f!=always;
            simfail+=!can[always];
            both+=(f!=always&&!can[always]);
        }
    }
    void all(int p=0){
        if(p==n){process();return;}
        for(auto [a,b]:types){l[p]=n*a;u[p]=n*b;all(p+1);}
    }
    void run(){
        all();
        cout<<"n cap edges boxes source-tests diff no-min both nonempty-blocked "
            <<n<<" "<<cap/n<<" "<<arcs.size()/2<<" "<<feasible<<" "<<tests<<" "
            <<diff<<" "<<simfail<<" "<<both<<" "<<cuts<<endl;
    }
};
int main(){
    Mesh(4,1,2).run();
    Mesh(6,2,3).run();
    Mesh(6,5,3).run();
    Mesh(6,2,6).run();
}
