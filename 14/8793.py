from string import *

alphabet = digits + ascii_lowercase[:17]

for x in alphabet[::-1]:
    a = int(f"8796{x}32", 27)
    b = int(f"5529{x}72", 27)
    c = int(f"4398{x}78", 27)

    s = a+b+c

    if not s % 26:
        print(s / 26)
        break
