"""Finite check of the standard-character term under uniform conjugation."""
from fractions import Fraction
from itertools import permutations

def compose(a,b):
    return tuple(a[i] for i in b)

def inverse(p):
    return tuple(p.index(i) for i in range(len(p)))

def fixed(p):
    return sum(i==j for i,j in enumerate(p))

for n in range(2,6):
    group=list(permutations(range(n)))
    for p in group:
        square=compose(p,p)
        actual=sum(fixed(compose(square,compose(inverse(y),compose(p,y))))-1 for y in group)
        predicted=Fraction((fixed(square)-1)*(fixed(p)-1),n-1)
        assert Fraction(actual,len(group))==predicted
print('Conjugacy-class standard-character identity checked through S5.')
