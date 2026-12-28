"""Planar elimination and local half-space tests on transformed coordinates."""
def eliminate(data,a0,a1):
    # Each row is (x low,x high,y low,y high) in exponential coordinates.
    lo,hi=a0,a1
    cap=min((Y-1)/(x-1) for x,X,y,Y in data)
    for i,(x,X,y,Y) in enumerate(data):
        for u,U,v,V in data[i+1:]:
            lo=max(lo,(v-Y)/(U-x))
            hi=min(hi,(V-y)/(u-X))
    return lo,hi,cap

def direct(data,a0,a1):
    lo,hi,cap=eliminate(data,a0,a1)
    return lo<=hi and lo<cap

def local(data,a0,a1):
    for i,(x,X,y,Y) in enumerate(data):
        if Y-1<=a0*(x-1): return False
        for j in range(i+1,len(data)):
            u,U,v,V=data[j]
            if v-Y>a1*(U-x) or V-y<a0*(u-X): return False
            if (v-Y)*(x-1)>=(Y-1)*(U-x): return False
            for w,W,z,Z in data[j+1:]:
                if (v-Y)*(w-U)>(Z-v)*(U-x): return False
                if (V-y)*(W-u)<(z-V)*(u-X): return False
    return True
