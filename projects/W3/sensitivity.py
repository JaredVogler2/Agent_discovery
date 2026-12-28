"""Invert projective thresholds and bracket geometry and gain errors."""
from study import cases,emit,lower,m


def gap(theta,eps,pair):
    if 2*eps>=lower(theta,1)[pair]:
        return 1.
    if pair:
        beta=m.asin(m.sin(2*eps)/m.sin(theta))
    else:
        beta=m.atan(m.tan(2*eps)/m.tan(theta/2))
    ans=1-m.tan(m.pi/4-beta)**2
    assert abs(lower(theta,ans)[pair]-2*eps)<1e-12
    return ans


def main():
    angles,_,errors=cases()
    gain=max(abs(m.log(x))/2 for x in (.99,1.01))
    wave_mm=343.
    k=2*m.pi/wave_mm
    rows=[]
    for degrees in angles:
        theta=m.radians(degrees)
        motion=k/m.tan(theta/2)
        for e in errors:
            eps=m.radians(e)
            single=gap(theta,eps,False)
            dual=gap(theta,eps,True)
            first=gap(theta,eps+gain,False)
            both=min(first,gap(theta,eps+gain+motion,True))
            assert dual<=single+1e-12 and dual<=both+1e-12
            rows.append([degrees,e,theta/k,(m.pi-theta)/k,single,dual,m.degrees(gain),
                         m.degrees(motion),first,both])
    emit('sensitivity','theta epsilon mm1 mm2 single dual gain_deg motion_deg single_bound dual_bound',rows)


if __name__=='__main__':
    main()
