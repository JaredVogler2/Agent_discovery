from solver import S,F,solve

for n in (4,5,8,16,32,64):
    for case in ('line','quadratic','alt0','alt25','alt100'):
        v=[i if case=='line' else (i*i/2 if case=='quadratic' else (-1)**i) for i in range(n)]
        w=int(case[3:]) if case.startswith('alt') else 0
        x=[(int(z*S)-w*S//100,int(z*S)+w*S//100) for z in v]
        out,certs=solve(x)
        m,J,T,arg,e,f,a,b,*flags=out
        print(n,case,m,T,float(a),float(b),float(a/T) if T else '-',flush=True)
        if case in ('line','quadratic','alt100'):
            target=int(case=='quadratic')
            assert T==target and a<=target<=b
        else:
            assert T==F(4*(100-w),100) and e<=T<=f
            if n>=5:assert a>T
