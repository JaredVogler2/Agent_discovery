"""Direct two-axis quadrature for the selected sign anomaly."""
import numpy as np
from scipy.special import roots_legendre
from scipy.optimize import brentq
u,w=roots_legendre(80)
a,d,e=.3,.5,.65

def G(z):
    return (d*d/(d*d+(z[...,None]-e)**2+u*u)**2)@w

def eye(h):
    half=h*(a+h/2)/(np.sqrt(a*a+a*h+h*h/2)+a)
    left=half/2*(G((1+u)*half/2)@w)
    right=(h-half)/2*(G(half+(1+u)*(h-half)/2)@w)
    return left-right

den=d*d+e*e+u*u
print('coefficient',float(((d*d/den**2/a-4*e*d*d/den**3)@w)/4))
old=.2
for i in range(11):
    h=.2*2**(-i)
    print(h,f'{eye(h)/h**2:.9f}')
    if eye(h)*eye(old)<0:print('zero',f'{brentq(eye,h,old):.10f}')
    old=h
