table = {
        "q0,.": "1,r,q1",
        "q1,.": "0,r,q2", "q1,0": "0,r,q1", "q1,1": "1,r,q1",
        "q2,.": "1,r,q3",
        "q3,.": "0,s,q3"
}

steps = {"r": 1, "s": 0}

n = 5
l = "."*n

value = list(l + bin(537)[2:] + l)
state, move, caret = "q0", "r", n-1

while move != "s":
    print("".join(value))
    print(" " * caret + "^")
    new_v, move, state = table[f"{state},{value[caret]}"].split(',')
    value[caret] = new_v
    caret += steps[move]
    

print(int("".join(value).strip('.'), 2))
