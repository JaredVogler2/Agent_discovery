"""M2 blind cross-check using finite state transitions for each call."""
from collections import Counter,defaultdict
from itertools import accumulate,product
from pathlib import Path
from csv import reader

def records(file):
    return list(reader(Path(__file__).with_name(file).open()))[1:]

def test(p,P,H,D,R,scale=1):
    p=[v*scale for v in p]
    S=list(accumulate(p))
    after=[0]*len(S)
    after[-1]=S[-1]
    for i in range(len(p)-2,-1,-1):after[i]=max(after[i+1],S[i])
    peak=max(S)
    B=max(s+R*min(D,max(0,i-H+1)) for i,s in enumerate(S))
    for a in range(len(p)-2*H-D+1):
        start=a+H
        end=start+D-1
        stop=end+H
        states={(p[a],0):S[a]}
        for t in range(a+1,stop+1):
            choices=[0] if t==stop else [R] if start<=t<=end else range(R+1)
            fresh={}
            for x in choices:
                power=p[t]+x
                if power>P*scale:continue
                for (prev,total),prior in states.items():
                    if abs(power-prev)>2*scale:continue
                    key=power,total+x
                    value=max(prior,S[t]+total+x)
                    if key not in fresh or value<fresh[key]:fresh[key]=value
            states=fresh
            if not states:return 'infeasible',None
        peak=max(peak,min(max(v,tot+after[stop]) for (_,tot),v in states.items()))
    assert B<=peak<=B+2*(H-1)*R
    return 'excess' if peak>B else 'equal',peak

def metrics(p):
    s=list(accumulate(p))
    return (len(p),p[0],p[-1],s[-1],
            [(c,tuple(i for i,v in enumerate(q) if c==v)) for q in (p,s) for c in (min(q),max(q))])

def check_pairs():
    scores=defaultdict(list)
    seen={}
    for h,d,k,i,cap,values in records('profiles.csv'):
        H,D,K,I,P=map(int,(h,d,k,i,cap))
        p=tuple(map(int,values.split()))
        assert p[0]==p[-1]==sum(p)==0
        assert max(map(abs,p))<=P and all(abs(x-y)<=2 for x,y in zip(p,p[1:]))
        s=list(accumulate(p))
        assert max(s)==max(s[H+D-1:])
        key=H,D,K
        if I==0:seen[key]=p
        else:
            q=seen[key]
            assert metrics(q)==metrics(p)
            for j in range(1,K+1):
                assert Counter(p[t:t+j] for t in range(len(p)-j+1))==Counter(q[t:t+j] for t in range(len(q)-j+1))
        for scale in [1,2]:
            kind,peak=test(p,P,H,D,1,scale)
            assert peak==scale*max(s)+D+2*(H-1)*(1-I)
            scores[key,scale].append(peak)
    assert len(scores)==250 and all(len(v)==2 for v in scores.values())
    print('125 pairs both scales OK')

def small():
    cases={(int(t),tuple(map(int,p.split()))) for t,p in records('tiny.csv')}
    expected={(t,(0,*i,0)) for t in [5,6,7] for i in product(range(-2,3),repeat=t-1)
              if all(abs(x-y)<=2 for x,y in zip(i,i[1:]))}
    assert cases==expected and len(cases)==6025
    counts=Counter()
    for t,p in cases:
        for H,D in product(range(1,4),[1,2]):
            if 2*H+D-1<=t:
                for R in [0,1,2]:
                    counts[test(p,2,H,D,R)[0]]+=1
    print(counts,flush=True)

if __name__=='__main__':
    small()
    check_pairs()
