import csv,json
from collections import Counter
from optimize import solve
from orders import data,valid,status,orderstr


def run():
    counts=Counter()
    with open('quartets.csv','w',newline='') as f, open('witnesses.jsonl','w') as g:
        out=csv.writer(f,lineterminator='\n')
        out.writerow('mode depths total original orders possible_lb possible forced_lb forced'.split())
        for mode,depths,X in data():
            orders=valid(X)
            st=status(orders)
            counts[mode,st]+=1
            ans=[]
            if st in ['BC','CB']:
                for force in (False,True):
                    lo,k,W,final=solve(X,st,force)
                    ans.extend([lo,k])
                    g.write(json.dumps(dict(mode=mode,depths=depths,forced=force,cost=k,
                                            table=W,orders=list(map(orderstr,final))))+'\n')
                assert ans[0]<=ans[3]
            else:
                ans=['']*4
            out.writerow([mode,depths,sum(map(sum,X)),st,' '.join(map(orderstr,orders)),*ans])
            f.flush()
    print(counts)


if __name__=='__main__':
    run()
