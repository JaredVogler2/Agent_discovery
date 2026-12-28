"""Theoretical phase envelope in dimensionless units of one intact flank."""

def coefficients(g,H,direction):
    if H==0:
        return 0.,0.
    if direction=='direct':
        b=1-3*(1+g+H)/(2*(g+H)+1+(g+H+2)*(g+H)/g)
        return 0.,b
    a=3*(1+g)/(2*g+1+(g+2)*g/(g+H))-1
    return a,a

def f(v):
    return max(0,v)**2*(1-v)

def root(fun,lo,hi):
    for _ in range(65):
        t=(lo+hi)/2
        if fun(t)<0:
            lo=t
        else:
            hi=t
    return (lo+hi)/2

def envelope(g,H,q,direction):
    a,c=coefficients(g,H,direction)
    if c==0:
        return 1.,1.,0.,0.
    def time(x):
        return x-a*f(x)
    def shape(t):
        x=root(lambda v:time(v)-t,0,1) if a else t
        return f(x)

    if q>=time(2/3):
        high=4/27
        peak_time=time(2/3)
    else:
        d=root(lambda u:u*(1-a*(1/3-u*u/4))-q,0,2/3)
        high=d*(1/3-d*d/4)
        peak_time=time(1/3+d/2)
    if q<=time(1/3):
        d=root(lambda u:u*(1-a*(1/3-u*u))-q,0,1/3)
        low=d*(1/3-d*d)
        tied_time=time(1/3)
    elif q<1:
        tied_time=root(lambda t:2*shape(t)-shape(t+q),0,min(q,1-q))
        low=shape(tied_time)
    else:
        low=0.
        tied_time=0.
    return 1+c*low/q,1+c*high/q,tied_time,peak_time
