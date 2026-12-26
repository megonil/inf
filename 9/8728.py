# другой стиль

with open("8728.txt") as file:
    sums = []

    for line in file:
        s = sorted(list(map(int, line.split())))

        even = filter(lambda x: x % 2 == 0, s)
        odd = filter(lambda x: x % 2 != 0, s)

        div3 = list(filter(lambda x: x % 3 == 0, s))
        div5 = list(filter(lambda x: x % 5 == 0, s))

        cond1 = sum(even) < sum(odd)
        cond2 = len(div3) < len(div5)
        cond3 = sum(s)/len(s) >= (s[-1] - s[0])
        conds = [cond1, cond2, cond3]

        if any(conds) and not all(conds):
            sums.append(sum(s))

    print(abs(min(sums)))
