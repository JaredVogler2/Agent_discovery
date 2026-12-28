from optics import opt,mp,light,vertical,omega,gap,contrast,match,csv

def writer(f,headers):
    w=csv.writer(f,lineterminator='\n')
    w.writerow(headers.split())
    def row(*args):
        w.writerow(mp.nstr(i,42) if isinstance(i,mp.mpf) else i for i in args)
    return row

def challenge():
    with open('meters.csv','w') as f,open('eyes.csv','w') as g:
        meters=writer(f,'s mm c1 c2 c3 H1 H2 H4 H3 lower1 lower2 lower4')
        eyes=writer(g,'s mm d V_low V_high O_low O_high margin pass')
        for s in opt['s']:
            cuts=match(s)
            for mm,c in enumerate((cuts,[mp.nint(z*1000)/1000 for z in cuts])):
                upper=[contrast(light(j*s),c) for j in [1,2,4,3]]
                lower=[contrast(light(j*s,opt['a'][1]),c) for j in [1,2,4]]
                meters(s,mm,*c,*upper,*lower)
                for d in opt['eye_d']:
                    vals=[contrast(kernel(d,e),c) for kernel in [vertical,omega] for e in opt['eye_e']]
                    y=[v*(-1)**i for i,v in enumerate(vals)]
                    margin=max(min(y),-max(y))
                    eyes(s,mm,d,*vals,margin,int(margin>=mp.mpf('.03')))
                    if not mm and d==opt['eye_d'][0]:
                        print('s',float(s),*map(float,vals),'margin',float(margin))

def scaling():
    with open('scaling.csv','w') as f:
        out=writer(f,'m panel h delta exponent theory')
        for m in [1,2,3]:
            t=[mp.sin(j*mp.pi/(4*m))**2 for j in range(1,2*m)]
            for panel,offsets,p in [('flush',[0],4*m),('lower',opt['a'][1:],2*m),('both',opt['a'],2*m)]:
                prev=None
                for h in opt['scales']:
                    a=offsets[0]
                    c=[h*u for u in t] if panel=='both' else [mp.sqrt(a*a+u*h*(2*a+h))-a for u in t]
                    val=max(abs(gap(light(d,b),c,h)) for d in opt['meters'] for b in offsets)
                    exponent=mp.log(prev/val,2) if prev is not None else ''
                    out(m,panel,h,val,exponent,p)
                    prev=val
                print(m,panel,float(exponent),p)
if __name__=='__main__':
    challenge()
    scaling()
