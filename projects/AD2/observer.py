"""Observer error diagnostics and affine index illustration."""
from evaluate import writer
from optics import opt,mp,light,vertical,omega,gap,H,csv,match

def diagnostic():
    with open('observer.csv','w') as f:
        out=writer(f,'m a e type h delta D alpha target')
        for m in [1,2,3]:
            t=[mp.sin(j*mp.pi/(4*m))**2 for j in range(1,2*m)]
            for a in opt['a']:
                target=mp.mpf(1)/(4*m) if not a else mp.mpf(1)
                for e in opt['eye_e']:
                    for kernel in (vertical,omega):
                        prev=None
                        for h in opt['scales']:
                            cuts=[mp.sqrt(a*a+u*h*(2*a+h))-a for u in t]
                            delta=max(abs(gap(light(d,a),cuts,h)) for d in opt['meters'])
                            value=abs(gap(kernel(opt['eye_d'][0],e),cuts,h))
                            alpha=mp.log(prev[1]/value)/mp.log(prev[0]/delta) if prev else ''
                            out(m,a,e,kernel.__name__,h,delta,value,alpha,target)
                            prev=delta,value
                        flag=abs(alpha-target)>(mp.mpf('.25') if a else mp.mpf('.10'))
                        print(m,float(a),float(e),kernel.__name__,float(alpha),float(target),flag)

def illustration():
    with open('illustration.csv','w') as f:
        out=writer(f,'s e A_lux B_lux A_index B_index')
        for s in map(mp.mpf,['0.8','1']):
            cuts=match(s)
            for e in opt['eye_e']:
                p=vertical(opt['eye_d'][0],e)
                A=[1250*(p(H)-p(0)+j*gap(p,cuts)) for j in (1,-1)]
                out(s,e,*A,*(mp.mpf('0.184')+mp.mpf('0.0000622')*v for v in A))

if __name__=='__main__':
    diagnostic()
    illustration()
