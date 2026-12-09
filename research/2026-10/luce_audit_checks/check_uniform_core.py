from itertools import permutations
from collections import defaultdict, Counter
from math import factorial, comb

def cycles(p):
    seen = set(); out=[]
    for a in range(len(p)):
        if a in seen: continue
        c=[]; b=a
        while b not in seen:
            seen.add(b); c.append(b); b=p[b]
        out.append(c)
    return out

def stirling_row(m):
    a=[1]
    for j in range(1,m+1):
        b=[0]*(j+1)
        for k,x in enumerate(a):
            b[k]+=(j-1)*x; b[k+1]+=x
        a=b
    return Counter({k:x for k,x in enumerate(a) if x})

for n in range(1,7):
    groups={}
    for p in permutations(range(n)):
        cs=cycles(p)
        for mask in range(1<<n):
            S={i for i in range(n) if mask>>i&1}
            key=(mask,tuple(p[i] for i in range(n) if i not in S))
            D=sum(not (set(c)&S) for c in cs)
            if key not in groups: groups[key]=(D,Counter())
            old,hist=groups[key]
            assert old==D
            hist[len(cs)-D]+=1
    for (mask,_),(D,hist) in groups.items():
        m=mask.bit_count()
        assert hist==stirling_row(m), (n,mask,D,hist)
    print(f'n={n}: {len(groups)} conditional completion classes passed',flush=True)
