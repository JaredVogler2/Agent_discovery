"""Synthetic first-arrival data, deterministic Python 3.12. No real event data."""
import csv
from math import sin,cos,tau,hypot,radians
from random import Random
from pathlib import Path
from itertools import product

ROOT=Path(__file__).resolve().parent
SEPARATIONS=(30,60,90,120,150,180)
DELAYS=(0,120,240,360)
N=24

def point(r,t):
    return (r*cos(t),r*sin(t))

def experiment(seed=7802026,singles=1000,pairs=250):
    rng=Random(seed)
    gauges=[point(150,tau*i/N) for i in range(N)]
    scene=0
    for deg,delay in [(0,0),*product(SEPARATIONS,DELAYS)]:
        for _ in range(pairs if deg else singles):
            theta=rng.random()*tau
            axis=rng.random()*tau
            shift=rng.randint(-600,600)
            errors=[rng.uniform(-19.5,19.5) for _ in gauges]
            sources=[(*point(90,theta),0)]
            if deg:
                sources.append((*point(90,theta+radians(deg)),delay))
            ca,sa=cos(axis),sin(axis)
            for anis in (0,1):
                codes=[]
                for (x,y),noise in zip(gauges,errors):
                    arrivals=[]
                    for xs,ys,time in sources:
                        u,v=x-xs,y-ys
                        if anis:
                            u,v=1.10*(ca*u+sa*v),.90*(ca*v-sa*u)
                        arrivals.append(time+hypot(u,v)/.2)
                    codes.append(round(min(arrivals)+shift+noise))
                yield scene,len(sources),deg,delay,anis,theta,axis,shift,' '.join(map(str,codes))
            scene+=1

if __name__=='__main__':
    with (ROOT/'raw.csv').open('w') as fp:
        w=csv.writer(fp,lineterminator='\n')
        w.writerow('scene sources separation delay anisotropic bearing axis shift seconds'.split())
        w.writerows(experiment())
