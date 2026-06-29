inp = '1234'
length = len(inp)




p1 = 1
p2 = 1

for i in range(1, length + 1):
    p3 = p1 + p2
    p1 = p2
    p2 = p3

print(p2)