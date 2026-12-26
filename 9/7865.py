with open("7865.txt") as file:
    n = 6
    data = [list(map(int, line.split())) for line in file]
    table = [[] for _ in range(n)]

    for line in data:
        for j in range(n):
            cell = line[j]
            table[j].append(cell)

    result = 0

    for line in data:
        interesting = 0
        arith = sum(line)/n

        for j in range(n):
            cell = line[j]

            # не забыть сделать -1 для table[j].count(cell), потому что считаем только в других ячейках
            interesting += line.count(cell) == 1 and table[j].count(cell) - 1 >= 30 and cell > arith

        result += interesting == 1


    print(result)
