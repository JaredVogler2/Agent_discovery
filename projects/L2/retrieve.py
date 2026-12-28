"""Retrieve AWS Terrarium tiles to an external cache, archive integer elevations."""
import csv,hashlib,io,sys,zlib,struct,time
from pathlib import Path
from urllib.request import urlopen
from PIL import Image

def main(root):
    root.mkdir(parents=True,exist_ok=True)
    table=[]
    for x,y in [(655,1583),(656,1583),(655,1584),(656,1584)]:
        url=f'https://s3.amazonaws.com/elevation-tiles-prod/terrarium/12/{x}/{y}.png'
        key=f'{x}_{y}'
        file=root/(key+'.png')
        if not file.exists():
            for i in range(3):
                try:
                    with urlopen(url,timeout=30) as f:
                        data=f.read()
                        print(key,f.headers.get('X-Imagery-Sources'),flush=True)
                    Image.open(io.BytesIO(data)).verify()
                    file.write_bytes(data)
                    break
                except Exception as e:
                    print(key,e,flush=True)
                    if i==2:raise
                    time.sleep(2**i)
        png=file.read_bytes()
        im=Image.open(io.BytesIO(png))
        assert im.size==(256,256) and im.mode in ['RGB','RGBA']
        if im.mode=='RGBA':assert im.getchannel('A').getextrema()==(255,255)
        rgb=im.convert('RGB').tobytes()
        elev=[(r-128)*65536+g*256+b for r,g,b in zip(*[rgb[i::3] for i in range(3)])]
        out=struct.pack('<65536i',*elev)
        table.append([key,url,hashlib.sha256(png).hexdigest(),hashlib.sha256(out).hexdigest()])
        Path(key+'.z').write_bytes(zlib.compress(out,9))
    with open('tiles.csv','w') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('key url png_sha256 height_sha256'.split())
        w.writerows(table)
if __name__=='__main__':main(Path(sys.argv[1]))
