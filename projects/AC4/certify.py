import csv
from geometry import geometry,certificate,envelope,spline,F,centers
from search import ref,verify

cases=[('primary',18,1000,0,False),('error',18,1000,5,False),
       ('gentle',12,1000,0,False),('steep',24,1000,0,False),
       ('narrow',18,500,0,False),('point',18,0,0,False),('monotone',18,1000,0,True)]

def load():
    with open('witnesses.csv') as file:
        rows=list(csv.DictReader(file))
    assert [int(r['tenths_m']) for r in rows]==list(range(121))
    result={}
    for tag in ['R4','R2','R4mono']:
        f=[F(r[tag]) for r in rows]
        verify(f,tag[:2],tag.endswith('mono'))
        result[tag]=f
    return result

if __name__=='__main__':
    witnesses=load()
    with open('bounds.csv','w') as file:
        out=csv.writer(file,lineterminator='\n')
        out.writerow(['n','case','layout','lower','upper_if_witness'])
        for n in (512,4096):
            dist=geometry(n)
            out.writerow([n,'nominal','all',*certificate(spline(ref),dist,n,F(1,12))])
            for tag,f in witnesses.items():
                out.writerow([n,'witness',tag,*certificate(spline(f),dist,n,F(18,100))])
            for name,L,a,err,mono in cases:
                for tag in centers:
                    u,_=certificate(envelope(tag,L,a,err,mono),dist,n,F(L,100))
                    out.writerow([n,name,tag,u,''])
