"""H, u have T entries. V, B have T+1 entries. All are counts."""
def feasible(h,v,b,w):
    # Fill required exits from each stock as early as possible
    early = 0
    for i, capacity in enumerate(h):
        late_room = b[0] if i==0 else min(b[i],h[i-1]-early)
        early = max(0,v[i]-v[i+1]-w[i]-late_room)
        if early>capacity:
            return False
    return True

def cost(h,v,b,u):
    # Best score through month t if selected or omitted from the dual set.
    # No end penalty charged until leaving a selected run.
    absent = inside = 0
    for i,H in enumerate(h):
        absent,inside = (max(absent,inside-min(b[i],v[i])),
                         max(absent,inside)+H-u[i]-v[i])
    return max(absent,inside-min(b[-1],v[-1]))

def critical(h,v):
    # B = H. For zero hidden, Hall requires each run's residual demand
    # <= all incident stocks combined (including full final stock).
    numerator,denominator,start,end = 0,1,None,None
    for i in range(len(h)):
        units,supply = 0,v[i]
        for j in range(i,len(h)):
            units += h[j]
            supply += v[j+1]
            if (units-supply)*denominator>units*numerator:
                numerator,denominator,start,end = units-supply,units,i,j
    return numerator,denominator,start,end
