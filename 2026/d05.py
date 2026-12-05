DAY,_,_=__file__.rpartition('.')

from alg.file import download_input
download_input(DAY)

r=[]

with open(f'{DAY}.txt','r')as F:
    for l in F:
        l=l.rstrip('\n')
        l=[v[1:-1]for v in l.split()]
        r+=l
        
def change(d,m):
    if '->' in m:
        a,b=m.split('->')
        return int(str(d).replace(a,b))
    if '*' in m:
        return d*int(m[1:])
    if '/' in m:
        return d//int(m[1:])
    if m=='oct':
            return int(oct(d)[2:])
    if m=='bksp':
            return d//10
    else:
         return d*10+int(m)

s={0}
for i in range(3):
    n=set()
    for v in s:
         for m in r:
            n|={change(v,m)}
    s=n
print(sum(int(v)for v in s))

# ---

s={0}
while 1:
    n={*s}
    for v in s:
         for m in r:
            x=change(v,m)
            if x<=9999:
                 n|={x}
    if n==s:
         break
    s=n
print(sum(int(v)for v in s))