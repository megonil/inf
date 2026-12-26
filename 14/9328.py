start = 10**12 - 10**12 % 16001
for x in range(start, 0, -16001):
    b = bin(x)[2:]
    if b.count('0') == 4*b.count('1'):
        print(x / 16001)
        break
