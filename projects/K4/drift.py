"""Bounded calibration/coherence witnesses and direct harmonic evaluation."""
from templates import (np,csv,Path,json,sys,psf,RectBivariateSpline,gaussian_filter,shifts,ANGLE)

AMP=.001


def interp(A):
    coords=[.02*(np.arange(n)+.5-n/2) for n in A.shape]
    return RectBivariateSpline(*coords,A)


def modulation(spline,xy,f,amp,jitter,sign,n):
    # Positive sign means plus star modulated, negative means minus.
    c=np.cos(np.arange(n)*(2*np.pi/n))
    displacement=jitter[:,None,None,None,:]*c[None,None,None,:,None]
    dx,dy=np.moveaxis(xy[:,:,:,None,:]-sign*displacement,-1,0)
    image=spline.ev(dy,dx)
    coef=np.array([1-f,f])[None,:,None,None]+amp[:,None,None,None]*c[None,None,None,:]*np.array(
        [sign<0,sign>0])[None,:,None,None]
    return ((coef*image).sum(axis=1)@c)*(2/n)


def test(group,f,n):
    state=[]
    ratios=[]
    for raw,B,spline,xy in group:
        y=B.T@raw[:,1,:,0,None]
        x=B.T@raw[:,0,:,0,None]
        D=(1-f)*raw[:,0,:,1:]+f*raw[:,1,:,1:]
        A=B.T@D
        cross=np.cross(A[...,0],A[...,1])
        cross/=np.linalg.norm(cross,axis=1)[:,None]
        X=(cross*x[...,0]).sum(-1)
        Y=(cross*y[...,0]).sum(-1)
        ratios.append(Y/X)
        state.append((X,Y,A,D,B,spline,xy,raw))
    ratios=np.array(ratios)
    assert (ratios>0).all()
    lo,hi=ratios.min(0),ratios.max(0)
    c=np.sqrt(lo*hi)
    eps=(np.sqrt(hi)-np.sqrt(lo))/(np.sqrt(hi)+np.sqrt(lo))
    aa=AMP*2*c/(c+ratios)
    bb=aa*ratios
    assert np.max(abs(aa/AMP-1)-eps)<1e-12
    assert np.max(abs(bb/(c*AMP)-1)-eps)<1e-12
    X,Y=(np.stack([r[t] for r in state]) for t in [0,1])
    slope=(X*Y).sum(0)/(X**2).sum(0)
    baseline=AMP*np.sqrt(np.mean((Y-X*slope)**2,axis=0))
    collected=[]
    for a,b,(X,Y,A,D,B,spline,xy,raw) in zip(aa,bb,state):
        delta=a[:,None]*raw[:,1,:,0]-b[:,None]*raw[:,0,:,0]
        shift=(-.5*np.linalg.pinv(A)@(delta@B)[...,None])[...,0]
        residual=delta+2*(D@shift[...,None])[...,0]
        assert np.max(abs(residual@B))<1e-13
        measured=modulation(spline,xy,f,a,shift,1,n)-modulation(spline,xy,f,b,shift,-1,n)
        collected.append([np.linalg.norm(z,axis=1) for z in
                          (shift,residual@B,residual,measured@B,measured)])
    stats=np.array(collected)
    mx=stats[:,0,:].max(0)
    lin,pix,full,fpix=np.sqrt(np.mean(stats[:,1:,:]**2,axis=0))
    return np.column_stack((lo,hi,eps,mx,lin,pix,baseline,full,fpix,full/baseline))


def main(cache):
    geom=json.loads(Path('geometry.json').read_text())
    with open('files.csv') as src:
        refs=list(csv.DictReader(src))
    with np.load('responses.npz') as source,open('drift.csv','w',newline='') as f:
        out=csv.writer(f)
        out.writerow('set model f theta lo hi eps max_point lin pixel baseline exact exact_pixel ratio'.split())
        for start in (0,4):
            for k,label in [(1,'prf'),(2,'smooth')]:
                group=[]
                for i in range(start,start+4):
                    g=geom[i]
                    xy=np.array(g['xy'])
                    B=np.linalg.qr(np.column_stack((np.ones(len(xy)),xy)))[0]
                    A=psf(cache,g,refs[i]['prf_sha256'])
                    spline=interp(A if k==1 else gaussian_filter(A,3))
                    group.append((source['q'+str(i)][k,4],B,spline,shifts(g)[4]))
                for frac in (.2,.5):
                    result=test(group,frac,64)
                    doubled=test([(z[[0,-1]],B,s,xy[[0,-1]]) for z,B,s,xy in group],frac,128)
                    err=abs(doubled[:,7:9]-result[[0,-1],7:9]).max()
                    for angle,row in zip(ANGLE,result):
                        out.writerow([geom[start]['kic'],label,frac,angle,*row])
                    eps,jitter=result[:,2],result[:,3]
                    print(geom[start]['kic'],label,frac,
                          'counts',*[int(((eps<=a)&(jitter<=b)).sum()) for a,b in
                                     [(.01,.0003),(.001,.0003),(.01,.0001)]],
                          int((result[:,-1]<.01).sum()),'max quadrature diff',err)
                    print('median',np.median(result,axis=0))
                    print('maximum',np.max(result,axis=0))


if __name__=='__main__':
    main(Path(sys.argv[1]))
