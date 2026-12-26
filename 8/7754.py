from string import *
from itertools import *

chars = ascii_lowercase[:10]
alphabet = digits + chars

def v(x):
    return int(x, 20)

result = 0

for p in product(alphabet, repeat=5):
    result += all(v(a) % 2 != v(b) % 2 for a, b in zip(p, p[1:])) and (v(p[0]) + v(p[-1])) == 26

print(result)

