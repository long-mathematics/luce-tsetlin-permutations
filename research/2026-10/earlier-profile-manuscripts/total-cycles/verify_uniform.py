"""Exact uniform reference for the October total-cycle draft."""
from collections import Counter
from fractions import Fraction as Q
from itertools import permutations
from math import comb, factorial, perm, prod


def cycles(p):
    unseen=set(range(len(p)))
    k=0
    while unseen:
        i=next(iter(unseen))
        k+=1
        while i in unseen:
            unseen.remove(i)
            i=p[i]
    return k


def check(n):
    counts=Counter(cycles(p) for p in permutations(range(n)))
    for z in range(n+1):
        assert sum(freq*z**k for k,freq in counts.items()) == prod(z+j for j in range(n))
    moments=[Q(sum(perm(k,r)*f for k,f in counts.items()),factorial(n)) for r in range(5)]
    cumulants=[0]
    for r in range(1,5):
        value=moments[r]-sum(comb(r-1,j-1)*cumulants[j]*moments[r-j] for j in range(1,r))
        harmonic=sum(Q(1,j**r) for j in range(1,n+1))
        assert value == (-1)**(r-1)*factorial(r-1)*harmonic
        cumulants.append(value)


if __name__=='__main__':
    for n in range(1,9):
        check(n)
    print('Equal-rate generating polynomials and four factorial cumulants verified through order eight.')
