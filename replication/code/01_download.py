"""Acquire the canonical four public-use CSVs; never overwrite existing data."""
from pathlib import Path
from urllib.request import urlretrieve
import hashlib
ROOT=Path(__file__).resolve().parents[1]
RAW=ROOT/'data/raw'
FILES={'France':'prgfrap1.csv','Spain':'prgespp1.csv','Germany':'prgdeup1.csv','United States':'prgusap1_2012.csv'}
BASE='https://webfs.oecd.org/piaac/cy1-puf-data/CSV/'
if __name__=='__main__':
    RAW.mkdir(parents=True,exist_ok=True)
    for name in FILES.values():
        file=RAW/name
        if not file.exists():
            tmp=file.with_suffix('.part')
            urlretrieve(BASE+name,tmp)
            tmp.rename(file)
        print(name, file.stat().st_size, hashlib.sha256(file.read_bytes()).hexdigest())
