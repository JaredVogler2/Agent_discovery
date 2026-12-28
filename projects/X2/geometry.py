"""Synthetic solar geometry with uniform terrestrial spin. Coordinates remain geocentric."""
from itertools import product
from mpmath import mp

mp.dps=70
deg=mp.pi/180
day=mp.mpf(86164)
spin=2*mp.pi/day
orbit=2*mp.pi/(mp.mpf('365.256')*86400)
eps=mp.mpf('23.44')*deg
lat=35*deg
peri=mp.mpf('282.94')*deg
pitch=mp.matrix([30,-20,100])
axes=mp.matrix([[0,1,0],[-mp.sin(lat),0,mp.cos(lat)],[mp.cos(lat),0,mp.sin(lat)]])


def rz(a):
    c,s=mp.cos(a),mp.sin(a)
    return mp.matrix([[c,-s,0],[s,c,0],[0,0,1]])


def rx(a):
    c,s=mp.cos(a),mp.sin(a)
    return mp.matrix([[1,0,0],[0,c,-s],[0,s,c]])


def sequence():
    return enumerate(product(('circle','ellipse'),range(0,360,60),(1,14,28),(15,30,45),(0,-12,12)))


def longitude(l0,t,model):
    if model=='circle':
        return l0+orbit*t,orbit
    e=mp.mpf('.0167')
    f=l0-peri
    k=mp.sqrt(1-e*e)
    initial=mp.atan2(k*mp.sin(f),e+mp.cos(f))
    mean=initial-e*mp.sin(initial)+orbit*t
    E=mean
    for _ in range(9):
        E-=(E-e*mp.sin(E)-mean)/(1-e*mp.cos(E))
    return peri+mp.atan2(k*mp.sin(E),mp.cos(E)-e), orbit*k/(1-e*mp.cos(E))**2


def trajectory(spec):
    model,L,M,phi,tilt=spec
    l0=L*deg
    a=mp.atan2(mp.cos(eps)*mp.sin(l0),mp.cos(l0))
    T=rx(-tilt*deg)*axes
    samples=[day*(m+mp.mpf(i)*phi/360) for i in (-1,0,1) for m in (0,M)]
    return T,a,samples


def solar(spec,a,t,freeze=0):
    L,n=longitude(spec[1]*deg,t-freeze,spec[0])
    c,s=mp.cos(L),mp.sin(L)
    R=rz(-a-spin*t)*rx(eps)
    ray=R*mp.matrix([c,s,0])
    derivative=n*R*mp.matrix([-s,c,0])+spin*mp.matrix([ray[1],-ray[0],0])
    return ray,derivative


def shadow(d):
    return mp.matrix([pitch[0]-pitch[2]*d[0]/d[2],pitch[1]-pitch[2]*d[1]/d[2],1])
