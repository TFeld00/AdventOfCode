DAY,_,_=__file__.rpartition('.')

from collections import *
from math import prod

from alg.file import download_input
download_input(DAY)

r=[]

with open(f'{DAY}.txt','r')as F:
    for l in F:
        l=l.rstrip('\n')
        l=int(l)
        r+=[l]

c=Counter(r)

print(prod(v for v,_ in c.most_common(3)))

print(prod(v for v,_ in c.most_common()[-3:]))
