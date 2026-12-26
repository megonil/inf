from itertools import product
from string import ascii_lowercase, digits

alphabet = digits + ascii_lowercase[:4]

def v(x):
    return int(x, 14)

result = 0

for p in product(alphabet, repeat=5):
    s = ''.join(p)
    even = [x for x in p if x in alphabet[::2]]

    result += p[0] != '0' and len(even) == 2 and even[0] == even[1] and s.rfind(even[0]) - s.find(even[0]) == 2

print(result)
