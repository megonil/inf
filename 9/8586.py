with open("8586.txt") as file:
    result = 0

    for line in file:
        arr = list(map(int, line.split()))
        s = sorted(arr, reverse=True)

        even = list(filter(lambda x: x % 2 == 0, s))
        odd = list(filter(lambda x: x % 2 != 0, s))

        result += arr == s and len(even) < len(odd)

    print(result)
