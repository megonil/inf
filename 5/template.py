from itertools import count

def algorithm(n):
    b = bin(n)[2:]
    # преобразования там все дела
    return int(b, 2)

# verify
print(algorithm(17)==17)

for n in count(1):
    r = algorithm(n)

    if r > 123:
        # danger
        print(r)
        break
