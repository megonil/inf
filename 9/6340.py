with open("6340.txt") as file:
    n = 6
    data = [list(map(int, line.split())) for line in file]

    result = 0

    for line in data:
        interesting = list(filter(lambda x: line.count(x) > 1 and (sum(line.count(x) for line in data) - line.count(x)) % 2 == 0, line) )

        result += len(interesting) >= 1

    print(result)
