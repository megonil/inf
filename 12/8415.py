from itertools import count

# в задании не дано изначальное значение последовательность
# дано что после преобразования получилось 320 
# нужно найти то, что было

table = {
        "q0,.": ".,L,q1",
        "q1,.": ".,S,q1", "q1,0": "1,L,q1", "q1,1":"0,L,q1"
}

act = {"L": -1, "S": 0, "R": 1}

n = 5
l = "."*n


def algorithm(x):
    value = list(l + bin(x)[2:] + l)
    state, move, caret = "q0", "L", -n

    while move != "S":
        new_v, move, state = table[f"{state},{value[caret]}"].split(',')
        value[caret] = new_v
        caret += act[move]

    return int("".join(value).replace(".", ""), 2)


for x in count(1):
    if algorithm(x) == 320:
        print(x)
        break
