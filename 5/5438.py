from math import prod
from itertools import count

def algorithm(n, m):
    an = [int(i) for i in str(n) if int(i) % 2 == 0 and int(i) != 0]
    am = [int(i) for i in str(m) if int(i) % 2 == 0 and int(i) != 0]
    
    bn = [int(i) for i in str(n) if int(i) % 2 != 0]
    bm = [int(i) for i in str(m) if int(i) % 2 != 0]

    p1 = prod(an + am)
    p2 = prod(bn + bm)

    return abs(p1 - p2)

print(algorithm(256, 108)==91)

for m in count(1):
    if algorithm(120, m) == 29: 
        print(m)
        break
