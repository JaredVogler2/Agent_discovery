#define main original_main
#include "orbit.cpp"
#undef main
int main(){
    k=3;
    for(int a=2;a<=12;a++)for(int b=a+1;b<=12;b++)if(gcd(a,b)==1)
    for(int c=a*b;c<=a*b+20;c++)if(gcd(c,a*b)==1){
        n={a,b,c,0};
        L=a*b*c;
        for(int j=0;j<k;j++)h[j]=L/n[j];
        best=aligned=visits=0;
        phases(0,1);
        I d=0,w=0;
        for(int i=0;i<a;i++)for(int j=0;j<b;j++){
            int x=i*b,y=j*a;
            I gain=2LL*min(x,y)*(a*b-max(x,y));
            if(gain>d){
                d=gain;
                shift0={x,y,0,0};
                w=score()-aligned;
            }
        }
        cout<<a<<' '<<b<<' '<<c<<' '<<best-aligned<<' '<<d<<' '<<w<<' '<<visits<<'\n';
    }
}
