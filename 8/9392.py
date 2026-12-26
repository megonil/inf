from itertools import product

# очень важно sorted
alphabet = sorted("качели")


for i, t in enumerate(product(alphabet, repeat=6), 1):
    s = ''.join(t)

    if s[0] not in "чл" and s.count("и") == 1 and s.count("л") == 2 and i % 2 == 0:
        print(i)
