from geometry import mp,trajectory,solar,sequence,shadow
import csv

with open('inputs.csv','w',newline='') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow('case model L M phi tilt index nominal x y'.split())
    for case,spec in sequence():
        T,a,samples=trajectory(spec)
        for i,t in enumerate(samples+[mp.mpf(0)]):
            v,_=solar(spec,a,t+(420 if i<6 else 0))
            x,y,_=shadow(T*v)
            w.writerow([case,*spec,i,*(mp.nstr(u,62) for u in (t,x,y))])
