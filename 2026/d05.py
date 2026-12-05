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
        return str(d).replace(a,b)
    if '*' in m:
        return str(int(d)*int(m[1:]))
    if '/' in m:
        return str(int(d)//int(m[1:]))
    if m=='oct':
            return oct(int(d))[2:]
    if m=='bksp':
            return d[:-1] or '0'
    else:
         return d+m if d!='0' else m

s={'0'}
for i in range(3):
    n=set()
    for v in s:
         for m in r:
            n|={change(v,m)}
    s=n
print(sum(int(v)for v in s))

# ---

s={'0'}
while 1:
    n={*s}
    for v in s:
         for m in r:
            x=change(v,m)
            if len(x)<=4:
                 n|={x}
    if n==s:
         break
    s=n
print(sum(int(v)for v in s))