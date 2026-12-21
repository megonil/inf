def algorithm(n):
    b = bin(n)[2:]
    if n % 7 == 0:
        b += "01"
    else:
        d = bin(n // 7)[2:]
        b += d

    return int(b, 2)

print(algorithm(20)==82)
print(algorithm(14)==57)

results = []

for n in range(1, 1000):
    r = algorithm(n)

    if r < 1300 and n % 2 != 0:
        results.append(n)

print(max(results))

