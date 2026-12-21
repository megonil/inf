from string import *

alphabet = digits + ascii_lowercase

def base(x, n=15):
    s = ""
    while x>0:
        s = alphabet[x % n] + s
        x //= n

    return s

def algorithm(n):
    b = base(n)

    if n % 15 == 0:
        b += b[:2]
    else:
        d = base(n % 15 * 13)
        b += d

    return int(b, 15)

results = []

for n in range(1, 1000):
    r = algorithm(n)
    
    if r > 700:
        results.append(r)

print(min(results))
