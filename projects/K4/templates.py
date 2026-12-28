"""Build aperture samples [response type, separation, angle, star, pixel, flux/dx/dy]."""
from pathlib import Path
import csv,hashlib,json,sys
import numpy as np
from scipy.interpolate import RectBivariateSpline
from scipy.ndimage import gaussian_filter
from scipy.special import ndtr
from calibrate import fetch,fits

DIST=np.array([.01,.02,.04,.125,.25,.5])
ANGLE=np.arange(0,360,5)


def psf(cache,g,ref):
    raw=fetch(cache,g['cal'])
    assert hashlib.sha256(raw).hexdigest()==ref
    (head,_),*items=list(fits(raw))
    assert len(items)==5 and head['MODULE']==g['module'] and head['OUTPUT']==g['output']
    A=0
    for h,image in items:
        dx,dy=h['CDELT1P'],h['CDELT2P']
        assert dx==dy==.02
        pos=np.array([h['CRVAL1P'],h['CRVAL2P']])
        w=1/max(1,np.linalg.norm(pos-g['detector']))
        A=A+w*image.astype(float)
    assert np.isfinite(A).all()
    return A/(dx*dy*A.sum())


def gaussian(xy):
    s=.75
    z1,z2=(xy+.5)/s,(xy-.5)/s
    val=ndtr(z1)-ndtr(z2)
    grad=(np.exp(-z2*z2/2)-np.exp(-z1*z1/2))/(s*np.sqrt(2*np.pi))
    return np.stack([val.prod(-1),grad[...,0]*val[...,1],grad[...,1]*val[...,0]],axis=-1)


def empirical(xy,A):
    coords=[.02*(np.arange(n)+.5-n/2) for n in A.shape]
    assert abs(xy).max()<min(max(c) for c in coords)
    interp=RectBivariateSpline(*coords,A)
    x,y=np.moveaxis(xy,-1,0)
    return np.stack([interp.ev(y,x),-interp.ev(y,x,dy=1),-interp.ev(y,x,dx=1)],axis=-1)


def shifts(g):
    theta=np.radians(ANGLE)
    e=np.linalg.solve(np.array(g['wcs']),np.array([np.cos(theta),np.sin(theta)])).T
    e=e/np.linalg.norm(e,axis=1)[:,None]
    delta=DIST[:,None,None,None,None]*e[None,:,None,None,:]*np.array([-.5,.5])[None,None,:,None,None]
    return np.array(g['xy'])-delta


def main(cache):
    geometry=json.loads(Path('geometry.json').read_text())
    with open('files.csv') as src:
        files=list(csv.DictReader(src))
    result={}
    for i,g in enumerate(geometry):
        A=psf(cache,g,files[i]['prf_sha256'])
        xy=shifts(g)
        result['q'+str(i)]=np.stack([gaussian(xy),empirical(xy,A),empirical(xy,gaussian_filter(A,3))])
    np.savez_compressed('responses.npz',**result)


if __name__=='__main__':
    main(Path(sys.argv[1]))
