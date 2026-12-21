from itertools import count

def algorithm(n):
    b = bin(n)[2:]

    if b.count('1') % 2 == 0:
        b = "11" + b[2:] + "0"
    else:
        b = "10" + b[2:] + "1"

    return int(b, 2)

print(algorithm(9)==26)
print(algorithm(8)==17)

for n in count(1):
    r = algorithm(n)

    if r > 231:
        print(n)
        break
