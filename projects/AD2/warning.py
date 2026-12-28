"""Post-selection check of one optical cancellation."""
from optics import mp,gap,vertical,light,opt
a=opt['a'][1]
p=vertical(opt['eye_d'][0],opt['eye_e'][1])
coefficient=(mp.diff(p,0)/a-mp.diff(p,0,2))/4

def signed(h):
    cut=mp.sqrt(a*a+a*h+h*h/2)-a
    eye=gap(p,[cut],h)
    meter=max(abs(gap(light(d,a),[cut],h)) for d in opt['meters'])
    return eye,meter

def main():
    print('predicted coefficient',mp.nstr(coefficient,30))
    heights=opt['scales']
    prev=None
    for h in heights+[heights[-1]/2**j for j in range(1,7)]:
        value,delta=signed(h)
        alpha=mp.log(abs(prev[0]/value))/mp.log(prev[1]/delta) if prev else mp.nan
        if prev and value*prev[0]<0:
            lo,hi=h,prev[2]
            for _ in range(140):
                mid=(lo+hi)/2
                if value*signed(mid)[0]>0:
                    lo=mid
                else:
                    hi=mid
            print('zero',mp.nstr(lo,48),mp.nstr(hi,48))
        print(*(mp.nstr(i,18) for i in (h,value,delta,value/h**2,alpha)))
        prev=value,delta,h
    print('coefficient relative error',float(abs(value/h**2/coefficient-1)))
    print('ratio error',float(abs(alpha-1)))

if __name__=='__main__':
    main()
