table = {
        "q0,.": ".,L,q1",
        "q1,0": "1,L,q2", "q1,1": "0,L,q2",
        "q2,.": ".,S,q2", "q2,0": "1,L,q2", "q2,1": "1,L,q3",
        "q3,.": ".,S,q3", "q3,0": "0,L,q3", "q3,1": "0,L,q2"
}

steps = {"L": -1, "S": 0, "R": 1}

n = 5
l = "."*n

value = list(l + bin(992)[2:] + l)
state, move, caret = "q0", "L", -n

while move != "S":
    print("".join(value))
    print(" "*(len(value) + caret) + "^")

# можно добавить еще больше дебага
    new_v, move, state = table[f'{state},{value[caret]}'].split(',')
    value[caret] = new_v
    caret += steps[move]

print(int("".join(value).strip('.'), 2))
