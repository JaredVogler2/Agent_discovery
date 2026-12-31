"""Obtain the three unchanged CSV inputs at the registered commit. Requires GitHub access."""
from hashlib import sha256
from pathlib import Path
from urllib.request import urlopen
from ah1_verify import PIN,DIGEST

def main():
    folder=Path('input')
    folder.mkdir(exist_ok=True)
    for name,digest in DIGEST.items():
        dst=folder/(name+'.csv')
        url=f'https://raw.githubusercontent.com/JaredVogler2/Agent_discovery/{PIN}/projects/AH1/{dst.name}'
        if dst.exists():
            data=dst.read_bytes()
        else:
            with urlopen(url,timeout=40) as f: data=f.read()
        if sha256(data).hexdigest()!=digest:
            raise ValueError(f'{dst} does not match {PIN}. No overwrite performed.')
        if not dst.exists():
            with dst.open('xb') as fp: fp.write(data)
        print('verified',dst,digest)
if __name__=='__main__': main()
