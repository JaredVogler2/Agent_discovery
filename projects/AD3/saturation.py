"""Post-result check. Fix a status pattern and marginalize the common exposure history."""
from simulate import records,F
for scenario in ('markov','saturated'):
    p={}
    denominator,stream=records(scenario)
    for seq,mass in stream:
        if seq in [(3,1,2,0,0,0,0,0),(3,2,1,0,0,0,0,0)]:p[seq[1]]=mass
    chance=F(p[1],p[1]+p[2])
    print(scenario,'probability B holds higher discordance',chance,float(chance))
    if scenario=='markov':assert chance==F(1,2)
    else:assert F(1,2)<chance<=F(4,7)
