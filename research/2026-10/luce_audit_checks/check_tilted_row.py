from itertools import permutations
import numpy as np

def cyc(p):
    seen=set(); k=0
    for x in range(len(p)):
        if x in seen: continue
        k+=1; y=x
        while y not in seen:
            seen.add(y); y=p[y]
    return k

rng=np.random.default_rng(20261020)
checks=0
for m in range(2,8):
    perms=np.array(list(permutations(range(m))), dtype=int)
    ks=np.array([cyc(p) for p in perms])
    for trial in range(10):
        theta=rng.uniform(1,4,size=m)
        times=np.sort(rng.uniform(0,.06,size=m))
        time_of_destination=times[rng.permutation(m)]
        h=float(np.ptp(times)); beta=4*h
        base=-(theta[None,:]*time_of_destination[perms]).sum(axis=1)
        for z in (.6,1.,1.8):
            logw=base+ks*np.log(z); logw-=logw.max()
            w=np.exp(logw); w/=w.sum()
            for x in range(m):
                prob=np.bincount(perms[:,x],weights=w,minlength=m)
                for j in range(m):
                    if j==x: continue
                    ratio=prob[x]/(z*prob[j])
                    assert np.exp(-beta)-1e-12 <= ratio <= np.exp(beta)+1e-12
                    checks+=1
print(f'{checks} tilted one-row odds inequalities checked; no failure.')
