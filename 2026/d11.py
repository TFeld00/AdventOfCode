DAY,_,_=__file__.rpartition('.')

from alg.file import download_input
download_input(DAY)

r=[]

with open(f'{DAY}.txt','r')as F:
    for l in F:
        l=l.rstrip('\n')
        r+=[l]

val = 2026

for l in r:
    l=l.split()
    if len(l)==5:
        _,_,a,o,b=l
        if a=='acc':
            b=int(b)
            val=val+b
        elif b=='acc':
            a=int(a)
            val=a-val
    else:
        _,_,a,o,b,_,_,io,c = l
        c=int(c)
        if a=='acc':
            b=int(b)
            if io =='>':
                if val>c:val=val+b
            else:
                if val<c:val=val+b
        elif b=='acc':
            a=int(a)
            if io == '>':
                if val>c:val = a-val
            else:
                if val<c:val = a-val
print(val)

#---

def merge_ranges(ranges: list[tuple[int, int]]) -> list[tuple[int, int]]:
    """Merge overlapping or adjacent ranges. Returns a sorted list of non-overlapping ranges. Assumes each range's end is not before its start."""
    merged_ranges: list[tuple[int, int]] = []

    for start, end in sorted(ranges):
        if not merged_ranges or merged_ranges[-1][1] < start-1:
            merged_ranges.append((start, end))
        else:
            merged_ranges[-1] = (merged_ranges[-1][0], max(merged_ranges[-1][1], end))

    return merged_ranges


val=[(2026,2026)]

for l in r[::-1]:
    l=l.split()
    if len(l)==5:
        _,_,a,o,b=l
        if a=='acc':
            b=int(b)
            if o=='+':
                val=[(v-b,w-b) for v,w in val]
        elif b=='acc':
            a=int(a)
            if o=='-': # acc = a - acc
                val=[(a-w,a-v) for v,w in val]
    else:
        _,_,a,o,b,_,_,io,c = l
        c=int(c)
        if a=='acc':
            b=int(b)
            if o=='+':
                nx=[]
                for v,w in val:
                    x = v-b
                    y = w-b
                    if io == '>':
                        if y>c:
                            nx+=(max(c+1,x),y),
                        if v<=c:
                            nx+=(v,min(c,w)),
                    else:
                        if x<c:
                            nx+=(x,min(y,c-1)),
                        if w>=c:
                            nx+=(max(c,v),w),
                val=merge_ranges(nx)
        elif b=='acc':
            a=int(a)
            if o=='-': # acc = a - acc
                nx=[]
                for v,w in val:
                    y = a-v
                    x = a-w
                    if io == '>':
                        if y>c:
                            nx+=(max(c+1,x),y),
                        if v<=c:
                            nx+=(v,min(c,w)),
                    else:
                        if x<c:
                            nx+=(x,min(y,c-1)),
                        if w>=c:
                            nx+=(max(c,v),w),
                val=merge_ranges(nx)

print(sum(b-a+1 for a,b in val))
