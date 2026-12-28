"""PUDL public Parquet subsets, via byte ranges for the hourly file."""
import csv,io,hashlib,subprocess,tempfile,concurrent.futures,gzip,sys
from datetime import timedelta
import pyarrow.parquet as pq
import pyarrow.compute as pc

base='https://s3.us-west-2.amazonaws.com/pudl.catalyst.coop/stable/'
hourly=base+'core_epacems__hourly_emissions.parquet'
etag='b3f039c0c5e90c82af14004eacc105b8-94'
def download(u,args=()):
    return subprocess.check_output(['curl','-fsSL','--max-time','90','--retry','3',*args,u])

def write(path,header,rows):
    with open(path+'.csv','w') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(header.split())
        w.writerows(rows)

def eia():
    records=[]
    def table(name,columns):
        url=base+name+'.parquet'
        blob=download(url)
        records.append([url,len(blob),hashlib.sha256(blob).hexdigest()])
        return pq.read_table(io.BytesIO(blob),columns=columns.split())
    plants=table('core_eia__entity_plants','plant_id_eia state')
    ids=sorted(x['plant_id_eia'] for x in plants.to_pylist() if x['state']=='WV')
    def filter_plants(tab):
        return tab.filter(pc.is_in(tab['plant_id_eia'],value_set=__import__('pyarrow').array(ids,type=tab['plant_id_eia'].type)))
    fuel=filter_plants(table('core_eia923__monthly_generation_fuel',
        'plant_id_eia report_date prime_mover_code fuel_type_code_pudl energy_source_code fuel_consumed_mmbtu fuel_consumed_for_electricity_mmbtu net_generation_mwh'))
    rows=[]
    for a in fuel.to_pylist():
        date=a['report_date']
        if 2019<=date.year<=2024:
            rows.append([a['plant_id_eia'],date.year,date.month,*list(a.values())[2:]])
    write('eia','plant year month prime fuel source heat electric_heat net',sorted(rows,key=str))
    cross=filter_plants(table('core_epa__assn_eia_epacamd','plant_id_eia plant_id_epa emissions_unit_id_epa boiler_id generator_id report_year'))
    write('crosswalk','plant epa unit boiler generator year',sorted([list(a.values()) for a in cross.to_pylist()],key=str))
    write('sources','url bytes sha256',records)

def subset():
    def get(lo,hi):
        args=['--range',f'{lo}-{hi-1}','-H','If-Match: "'+etag+'"']
        raw=download(hourly,args)
        assert len(raw)==hi-lo
        return lo,hi,hashlib.sha256(raw).hexdigest(),raw
    size=4883852052
    blob=get(size-16386233,size)
    groups=[]
    with tempfile.TemporaryFile() as f:
        f.seek(blob[0])
        f.write(blob[-1])
        f.flush()
        table=pq.ParquetFile(f)
        meta=table.metadata
        assert meta.schema.names[0]=='state' and meta.schema.names[12]=='year'
        ranges=[]
        for i in range(meta.num_row_groups):
            row=meta.row_group(i)
            year,state=row.column(12).statistics,row.column(0).statistics
            if year.min>2024 or year.max<2019 or not state.min<='WV'<=state.max:continue
            groups.append(i)
            chunks=[row.column(j) for j in range(row.num_columns)]
            def start(c):
                return c.dictionary_page_offset if c.has_dictionary_page else c.data_page_offset
            lo=min(start(c) for c in chunks)
            hi=max(start(c)+c.total_compressed_size for c in chunks)
            if ranges and lo-ranges[-1][1]<1200000:
                ranges[-1]=(ranges[-1][0],hi)
            else:ranges.append((lo,hi))
        print('groups',len(groups),'ranges',len(ranges),'MB',sum(hi-lo for lo,hi in ranges)//10**6,flush=True)
        check=[blob[:3]]
        with concurrent.futures.ThreadPoolExecutor(4) as pool:
            for lo,hi,sha,raw in pool.map(lambda r:get(*r),ranges):
                f.seek(lo)
                f.write(raw)
                check.append([lo,hi,sha])
        f.flush()
        write('ranges','start stop sha256',check)
        cols='state plant_id_eia plant_id_epa emissions_unit_id_epa operating_datetime_utc operating_time_hours gross_load_mw heat_content_mmbtu'.split()
        rows=[]
        for i in groups:
            t=table.read_row_group(i,columns=cols)
            selected=t.filter(pc.equal(t['state'],'WV'))
            for r in selected.to_pylist():
                time=r['operating_datetime_utc']-timedelta(hours=5)
                if not 2019<=time.year<=2024:continue
                rows.append([r['plant_id_eia'],r['plant_id_epa'],r['emissions_unit_id_epa'],time.strftime('%Y%m%d%H'),*list(r.values())[5:]])
    with gzip.GzipFile('hourly.csv.gz','wb',mtime=0,compresslevel=6) as data:
        with io.TextIOWrapper(data,encoding='utf8') as f:
            w=csv.writer(f,lineterminator='\n')
            w.writerow('plant epa unit stamp hours mw heat'.split())
            w.writerows(sorted(rows,key=lambda r:tuple(map(str,r[:4]))))

if __name__=='__main__':
    eia()
    subset()
