def count0(n):
    result = 0
    while n:
        result += n % 75 == 0
        n //= 75

    return result

mz = float('inf')
for x in range(32000, 0, -1):
    n = 75**314 + 75 ** 118 - x
    mz = min(mz, count0(n))

print(mz)
