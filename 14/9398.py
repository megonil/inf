from string import *

alphabet = digits + ascii_lowercase

def v(s, x):
    s = s.replace("x", alphabet[x])
    return int(s, 23)


for x in range(23):
    a = "14353x17"
    b = "137x21"
    
    s = v(a, x) + v(b, x)
    if s % 22 == 0:
        print(s / 22)
        break
    
