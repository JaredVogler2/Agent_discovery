from edge import np, event, score, shared, independent
import pandas as pd

def run(s,g,width,extra=False):
    row={}
    for meth,fn in [('i',independent),('s',shared)]:
        for w in [None,width]+([.01,.10,.20] if extra and meth=='s' else []):
            tag=meth+str(round(100*(w or 0)))
            l,h=fn(s,g,w)
            assert (np.isnan(l) and np.isnan(h)) or 0<l<=h+1e-8
            row[tag+'l']=l;row[tag+'h']=h
    for inner,outer in [('s0','i0'),('i'+str(round(width*100)),'i0'),
                        ('s'+str(round(width*100)),'s0'),
                        ('s'+str(round(width*100)),'i'+str(round(width*100)))]+(
                        [('s1','s5'),('s5','s10'),('s10','s20')] if extra else []):
        a=row[inner+'l']; b=row[inner+'h']
        assert np.isnan(a) or (a>=row[outer+'l']-1e-7 and b<=row[outer+'h']+1e-7)
    raw=[score(r,np.ones(3)) for r in s]
    scaled=[y*(z/r[0].sum())**2 for y,z,r in zip(raw,g,s)]
    return dict(raw=raw[0]/raw[1],scaled=scaled[0]/scaled[1],**row)

def check(s,g,row):
    grid=np.indices((17,)*3).reshape(3,-1)/16+1
    values=[score(r,grid) for r in s]
    match=[abs(r[0]@grid/y-1) for r,y in zip(s,g)]
    for name,v in row.items():
        if not name.endswith('l'): continue
        tag=name[:-1]
        w=int(tag[1:])/100 or 2
        a,b=[m<=w for m in match]
        if tag[0]=='s':
            if not (a&b).any(): continue
            vals=(values[0]/values[1])[a&b]
            l,h=vals.min(),vals.max()
        else:
            if not (a.any() and b.any()):continue
            x,y=values[0][a],values[1][b]
            l,h=x.min()/y.max(),x.max()/y.min()
        assert l>=v-1e-7 and h<=row[tag+'h']+1e-7

def signs(df,tag):
    return ((df[tag+'l']>1+1e-8).astype(int)-(df[tag+'h']<1-1e-8).astype(int))

def wilson(k,n):
    c=1.96**2
    return ((k+c/2)+np.array([-1,1])*1.96*np.sqrt(k*(1-k/n)+c/4))/(n+c)

if __name__=='__main__':
    inputs=np.load('inputs.npz')
    for model in ['stable','variable']:
        rows=[]
        for i,(data,t,g) in enumerate(zip(inputs[model],inputs['truth'],inputs['gauge'])):
            s=[event(d) for d in data]
            y=[score(event(d),np.ones(3)) for d in t]
            row=run(s,g,.05,model=='stable')
            if i<50: check(s,g,row)
            rows.append(dict(idx=i,truth=y[0]/y[1],**row))
        df=pd.DataFrame(rows)
        df.to_csv(model+'.csv',index=False,float_format='%.12g')
        print(model)
        for name in df.columns:
            if not name.endswith('l'): continue
            tag=name[:-1]
            order=signs(df,tag)
            outside=(df[name]>df.truth+1e-7)|(df[tag+'h']<df.truth-1e-7)
            print(tag,'strict',int((order!=0).sum()),'empty',df[name].isna().sum(),
                  'miss',outside.sum(),'wrong',(order*(df.truth-1)<0).sum())
            if model=='stable':
                assert not outside.any() and df[name].notna().all()
        for tag in ['raw','scaled']:
            print(tag,'wrong',((df[tag]-1)*(df.truth-1)<0).sum())
        if model=='stable':
            for tag in ['s0','i5']:
                amb=(signs(df,tag)==0)
                extra=(amb & (signs(df,'s5')!=0)).sum()
                print('gain over',tag,extra,amb.sum(),wilson(extra,amb.sum()))
            diff=np.abs(pd.read_csv('independent.csv').set_index('index').sort_index().values-df[['s5l','s5h']].values)
            print('max absolute discrepancy %.3g'%diff.max())
            assert diff.max()<1e-7
