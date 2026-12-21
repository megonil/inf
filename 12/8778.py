table = {
        "q0,.": "1,R,q1",
        "q1,.": "1,R,q2", "q1,0": "1,R,q1", "q1,1": "0,R,q1",
        "q2,.": "0,R,q3",
        "q3,.": "1,S,q3"
}

act = {"L": -1, "S": 0,"R": 1}

n = 5
l = "."*n
print(bin(476)[2:])

value = list(l + bin(476)[2:] + l)
print(value[n])

state, move, caret = "q0", "R", n-1
while move != "S":
    print("".join(value))
    print(" "*caret + "^")
    new_v, move, state = table[f"{state},{value[caret]}"].split(',')
    value[caret] = new_v
    caret += act[move]

print(int("".join(value).replace(".", ""), 2))
