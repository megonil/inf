from itertools import product
from string import digits, ascii_lowercase

alphabet = digits + ascii_lowercase[:15]

def v(x):
    return int(x, 25)

result = 0

for p in product(alphabet, repeat=4):
    # genius
    result += p[0] != '0' and sum(x in alphabet[::2] for x in p) >= 1 and sum(ch in alphabet[16:] for ch in p) > 2

print(result)
