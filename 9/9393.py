f = open("9393.txt")

result = 0

for line in f:
    s = sorted(list(map(int, line.split())))
    
    recurring = set([i for i in s if s.count(i) == 2])
    not_recurring = sorted([i for i in s if s.count(i) == 1])
    
    result += len(recurring) == 2 and len(not_recurring) == 3 and (not_recurring[0] + not_recurring[-1])/2 < max(recurring)

print(result)

