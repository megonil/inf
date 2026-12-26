from string import digits, ascii_lowercase

alphabet = digits + ascii_lowercase

def transpose(x):
    return alphabet[alphabet.find(x)-9]

s = "deffed"
s = "".join(list(map(transpose, s)))

print(int(s, 26))
