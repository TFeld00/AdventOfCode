from datetime import datetime
import os
import requests

YEAR = 2026

path,_,_=__file__.rpartition('.')

def download_input(day_file):
    file = day_file+'.txt'
    day = int(day_file[-2:])

    if os.path.exists(file) and os.path.getsize(file) > 0:
        return
    
    url=f'https://adventofcode.com/{YEAR}/day/{day}/input'
    session=''
    print(path)
    with open(f'{path}.session','r')as F:
        session = F.readline().strip()

    r=requests.get(url,cookies={'session':session})
    if r.status_code == 404:
        return

    with open(file,'w')as F:
        F.writelines(r.text)
