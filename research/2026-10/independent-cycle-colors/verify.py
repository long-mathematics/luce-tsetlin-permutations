"""Check conditional cycle colors by summing all label assignments."""
from collections import Counter
from itertools import product
from math import factorial, prod


def partitions(n, least=1):
    if n == 0:
        yield ()
    for first in range(least, n+1):
        for rest in partitions(n-first, first):
            yield (first,) + rest


def check(lengths, p):
    n = sum(lengths)
    multiplicities = Counter()
    for colors in product(range(p), repeat=n):
        start = 0
        counts = [0]*p
        for size in lengths:
            color = sum(colors[start:start+size]) % p
            counts[color] += 1
            start += size
        multiplicities[tuple(counts)] += 1
    k = len(lengths)
    for counts in product(range(k+1), repeat=p):
        if sum(counts) == k:
            expected = p**(n-k)*factorial(k)//prod(factorial(c) for c in counts)
            assert multiplicities[counts] == expected
    return p**n


if __name__ == '__main__':
    cases = assignments = 0
    for n in range(1,7):
        for lengths in partitions(n):
            for p in (2,3):
                assignments += check(lengths,p)
                cases += 1
    print(f'{cases} cycle-type/color-count cases, {assignments} label assignments')
