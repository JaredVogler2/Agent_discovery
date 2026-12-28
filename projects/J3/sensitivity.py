"""Exploratory only, following inspection of registered findings."""
from analyze import panels, evaluate, save, combinations, carriers, defaultdict

def main():
    _,primary=next(panels())
    table=[]
    for x,y in combinations(carriers,2):
        pair=x+'-'+y
        routes=defaultdict(list)
        for row in primary[pair]:
            routes[row[0]].append(row)
        for r,rows in routes.items():
            if len(rows)<9:continue
            initial=evaluate(pair,rows,r)
            losses=[]
            for drop in rows:
                t=evaluate(pair,[v for v in rows if v!=drop],r)
                if not t['robust'] or float(t['baseline'])*float(initial['baseline'])<=0:
                    losses.append(drop[1])
            counts=[sum(row[i][1] for row in rows) for i in (2,3)]
            peak=max(rows,key=lambda row:row[2][1]+row[3][1])
            entry=dict(pair=pair,route=r,robust=initial['robust'],cancel_x=counts[0],cancel_y=counts[1],
                       peak_month=peak[1],peak_cancel=peak[2][1]+peak[3][1],
                       failed_omissions=' '.join(map(str,losses)))
            table.append(entry)
            if entry['robust']:print(entry)
    save('route_sensitivity',table)

if __name__=='__main__':main()
