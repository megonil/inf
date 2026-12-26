from math import comb

base = 14
liters = base - 10

n = 8
zeros = 2

# содержит два нуля
# n-1 чтобы ноль не стоял в начале
p1 = comb(n-1, 2)
# оставшиеся ненулевые цифры
rem = n - 2

# base-1 исключаем нули(чтобы не менять их кол-во)
# и убираем те варианты где количество букв равно 6 и 5(по порядку)
p2 = (base-1)**rem - liters**rem - liters**(rem-1)*9*rem

result = p1*p2

print(result)
