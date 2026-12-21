def algorithm(n):
    b = bin(n)[2:]

    if n % 2 == 0:
        b = "10" + b
    else:
        b = "1" + b + "01"

    return int(b, 2)

print(algorithm(4)==20)
print(algorithm(5)==53)


results = []
for x in range(1, 13):
    results.append(algorithm(x))

print(max(results))
